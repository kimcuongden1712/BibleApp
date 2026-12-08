// Run in use_figma after prepending TOKENS and ICON_SVGS from local source files.
// Collection/token helpers adapted from the bundled figma-generate-library scripts.
const createdNodeIds = [], mutatedNodeIds = [];
const page = await figma.getNodeByIdAsync('0:1');
await figma.setCurrentPageAsync(page);
page.name = 'Ngôi lời · MVP'; mutatedNodeIds.push(page.id);
const available = await figma.listAvailableFontsAsync();
const findFont = (family, style) => available.find(f => f.fontName.family === family && f.fontName.style === style)?.fontName;
const fonts = { ui: findFont('Inter','Regular'), medium: findFont('Inter','Medium'), serif: findFont('Noto Serif','Regular') };
if (!fonts.ui || !fonts.medium || !fonts.serif) throw new Error('Required font unavailable; inspect font list before construction.');
await Promise.all(Object.values(fonts).map(f => figma.loadFontAsync(f)));
function keep(n){createdNodeIds.push(n.id);return n;}
function rgb(hex){return {r:parseInt(hex.slice(1,3),16)/255,g:parseInt(hex.slice(3,5),16)/255,b:parseInt(hex.slice(5,7),16)/255};}
function syntax(v,key){v.setVariableCodeSyntax('WEB',`var(--nl-${key.replace(/\//g,'-')})`);v.setVariableCodeSyntax('ANDROID',`NgoiLoi.${key.replace(/\//g,'.')}`);}
async function createVariableCollection(name, modeNames){const collection=figma.variables.createVariableCollection(name);const modeIds={};collection.renameMode(collection.modes[0].modeId,modeNames[0]);modeIds[modeNames[0]]=collection.modes[0].modeId;for(const name of modeNames.slice(1))modeIds[name]=collection.addMode(name);return {collection,modeIds};}
const primitives = await createVariableCollection('Ngôi lời / Primitives',['Value']);
const palette = figma.variables.createVariableCollection('Ngôi lời / Semantic');
palette.renameMode(palette.modes[0].modeId,'Light');
let darkModeId = null, darkCollection = null;
try {darkModeId=palette.addMode('Dark');} catch(e){darkCollection=figma.variables.createVariableCollection('Ngôi lời / Semantic Dark');darkCollection.renameMode(darkCollection.modes[0].modeId,'Dark');}
const pv={}, vars={}, darkVars={}, variableIds=[];
for(const [mode,entries] of Object.entries(TOKENS.color)){
  for(const [key,t] of Object.entries(entries)){
    const v=figma.variables.createVariable(`color/${mode}/${key}`,primitives.collection,'COLOR');v.scopes=[];v.setValueForMode(primitives.modeIds.Value,{...rgb(t.$value),a:1});syntax(v,`primitive-${mode}-${key}`);pv[`${mode}/${key}`]=v;variableIds.push(v.id);
  }
}
for(const key of Object.keys(TOKENS.color.light)){
  const scopes=key==='divider'||key==='controlBorder'?['STROKE_COLOR']:key.startsWith('text')||key==='onPrimary'||key==='selectedText'||key==='error'?['TEXT_FILL','SHAPE_FILL','STROKE_COLOR']:['FRAME_FILL','SHAPE_FILL'];
  const v=figma.variables.createVariable(`color/${key}`,palette,'COLOR');v.scopes=scopes;v.setValueForMode(palette.modes[0].modeId,{type:'VARIABLE_ALIAS',id:pv[`light/${key}`].id});syntax(v,`color-${key}`);vars[key]=v;variableIds.push(v.id);
  if(darkModeId)v.setValueForMode(darkModeId,{type:'VARIABLE_ALIAS',id:pv[`dark/${key}`].id});
  else {const d=figma.variables.createVariable(`color/${key}`,darkCollection,'COLOR');d.scopes=scopes;d.setValueForMode(darkCollection.modes[0].modeId,{type:'VARIABLE_ALIAS',id:pv[`dark/${key}`].id});syntax(d,`color-dark-${key}`);darkVars[key]=d;variableIds.push(d.id);}
}
const numeric={};
for(const [key,value] of Object.entries({space4:4,space8:8,space12:12,space16:16,space20:20,space24:24,space32:32,radius8:8,radius12:12,radius16:16,radius28:28})){
  const v=figma.variables.createVariable(key,primitives.collection,'FLOAT');v.scopes=key.startsWith('space')?['GAP']:['CORNER_RADIUS'];v.setValueForMode(primitives.modeIds.Value,value);syntax(v,key);numeric[key]=v;variableIds.push(v.id);
}
function paint(key){return [figma.variables.setBoundVariableForPaint({type:'SOLID',color:{r:0,g:0,b:0}},'color',vars[key])];}
function fill(n,key){n.fills=paint(key);}
function radius(n,key){for(const field of ['topLeftRadius','topRightRadius','bottomLeftRadius','bottomRightRadius'])n.setBoundVariable(field,numeric[key]);}
function pad(n,value){for(const field of ['paddingTop','paddingBottom','paddingLeft','paddingRight'])n.setBoundVariable(field,numeric[`space${value}`]);}
const styleSpecs={
  body:{font:fonts.ui,size:16,line:24},label:{font:fonts.medium,size:14,line:20},caption:{font:fonts.ui,size:12,line:18},
  title:{font:fonts.medium,size:26,line:34},reading:{font:fonts.serif,size:20,line:34},chapter:{font:fonts.serif,size:32,line:42},brand:{font:fonts.serif,size:26,line:36}
};
const styles={};
for(const [name,spec] of Object.entries(styleSpecs)){const s=figma.createTextStyle();s.name=`Ngôi lời/${name}`;s.fontName=spec.font;s.fontSize=spec.size;s.lineHeight={unit:'PIXELS',value:spec.line};styles[name]=s;}
const textJobs=[];
function text(parent,name,value,style='body',color='textPrimary',width){const n=keep(figma.createText());n.name=name;const s=styleSpecs[style];n.fontName=s.font;n.fontSize=s.size;n.lineHeight={unit:'PIXELS',value:s.line};n.characters=value;if(width)n.resize(width,s.line);n.textAutoResize=width?'HEIGHT':'WIDTH_AND_HEIGHT';fill(n,color);parent.appendChild(n);textJobs.push(n.setTextStyleIdAsync(styles[style].id));return n;}
const icons={};let iconIndex=0;
for(const [name,svg] of Object.entries(ICON_SVGS)){
  const c=keep(figma.createComponent());c.name=`Icon/${name}`;c.description=`Lucide ${name}; editable vector icon imported from the local Lucide package.`;c.resize(24,24);c.layoutMode='HORIZONTAL';c.primaryAxisAlignItems='CENTER';c.counterAxisAlignItems='CENTER';c.fills=[];page.appendChild(c);c.x=-1500+(iconIndex%8)*72;c.y=140+Math.floor(iconIndex/8)*80;
  const art=figma.createNodeFromSvg(svg);c.appendChild(art);createdNodeIds.push(art.id,...art.findAll(()=>true).map(n=>n.id));art.resize(22,22);
  for(const vector of art.findAllWithCriteria({types:['VECTOR']})){if(vector.strokes.length)vector.strokes=paint('textPrimary');}
  icons[name]=c;iconIndex++;
}
const buttonVariants=[];
for(const kind of ['Primary','Secondary','Ghost','Destructive'])for(const state of ['Default','Pressed','Disabled']){
  const c=keep(figma.createComponent());c.name=`Kind=${kind}, State=${state}`;c.layoutMode='HORIZONTAL';c.primaryAxisAlignItems='CENTER';c.counterAxisAlignItems='CENTER';c.resize(160,48);pad(c,12);radius(c,'radius12');
  if(kind==='Primary')fill(c,'primary');else if(kind==='Secondary')fill(c,'surfaceSubtle');else if(kind==='Destructive')fill(c,'error');else c.fills=[];
  if(state==='Pressed')c.opacity=.85;if(state==='Disabled')c.opacity=.42;
  const label=text(c,'Label','Tiếp tục','label',kind==='Primary'||kind==='Destructive'?'onPrimary':'textPrimary');
  const property=c.addComponentProperty('Label','TEXT','Tiếp tục');label.componentPropertyReferences={characters:property};
  buttonVariants.push(c);
}
const buttonSet=keep(figma.combineAsVariants(buttonVariants,page));buttonSet.name='Button';buttonSet.description='Reusable 48px action. Kind expresses emphasis; State covers default, pressed and disabled. Label is editable. Color/radius/padding bound to Ngôi lời semantic tokens.';buttonSet.x=-1500;buttonSet.y=520;
buttonSet.children.forEach((n,i)=>{n.x=24+(i%3)*184;n.y=24+Math.floor(i/3)*72;});buttonSet.resize(584,336);
const cells=[];
for(const active of [false,true]){const c=keep(figma.createComponent());c.name=`Selected=${active?'True':'False'}`;c.resize(52,48);c.layoutMode='HORIZONTAL';c.primaryAxisAlignItems='CENTER';c.counterAxisAlignItems='CENTER';radius(c,'radius8');fill(c,active?'primary':'surfaceSubtle');const t=text(c,'Number','1','label',active?'onPrimary':'textPrimary');const k=c.addComponentProperty('Label','TEXT','1');t.componentPropertyReferences={characters:k};cells.push(c);}
const cellSet=keep(figma.combineAsVariants(cells,page));cellSet.name='Number cell';cellSet.description='44px+ chapter or verse picker cell; selected has explicit fill and accessible label in implementation.';cellSet.x=-840;cellSet.y=520;cells.forEach((n,i)=>{n.x=20+i*76;n.y=20;});cellSet.resize(196,88);
const navs=[];
for(const active of [false,true]){const c=keep(figma.createComponent());c.name=`Selected=${active?'True':'False'}`;c.resize(86,58);c.layoutMode='VERTICAL';c.primaryAxisAlignItems='CENTER';c.counterAxisAlignItems='CENTER';c.itemSpacing=4;c.fills=[];const icon=keep(icons.BookOpen.createInstance());c.appendChild(icon);const t=text(c,'Label','Đọc','caption',active?'primary':'textSecondary');const labelKey=c.addComponentProperty('Label','TEXT','Đọc');t.componentPropertyReferences={characters:labelKey};const swapKey=c.addComponentProperty('Icon','INSTANCE_SWAP',icons.BookOpen.id);icon.componentPropertyReferences={mainComponent:swapKey};if(active){const d=keep(figma.createEllipse());d.resize(4,4);fill(d,'primary');c.appendChild(d);}navs.push(c);}
const navSet=keep(figma.combineAsVariants(navs,page));navSet.name='Navigation item';navSet.description='Bottom navigation with visible label and selected dot. Swap icon via component property.';navSet.x=-840;navSet.y=680;navs.forEach((n,i)=>{n.x=20+i*110;n.y=20;});navSet.resize(244,98);
await Promise.all(textJobs);
const banner=keep(figma.createAutoLayout('VERTICAL'));banner.name='Design brief';banner.fills=[];banner.itemSpacing=12;banner.resize(1800,130);page.appendChild(banner);banner.x=120;banner.y=20;text(banner,'Product','Ngôi lời: Bible Kinh Thánh','chapter');text(banner,'Direction','MVP mobile · Đọc offline, tìm nhanh, lưu đoạn yêu thích','body','textSecondary');text(banner,'Prototype scope','Bản thiết kế tương tác · Nội dung mẫu từ PDF, chưa hiệu đính để phát hành.','caption','textSecondary');
await Promise.all(textJobs);
const section=keep(figma.createSection());section.name='MVP · Screens and prototype flow';section.x=120;section.y=210;section.resizeWithoutConstraints(1800,4100);section.fills=[{type:'SOLID',color:rgb('#EAECE5')}];
return {createdNodeIds,mutatedNodeIds,pageId:page.id,screenSectionId:section.id,fonts,styles:Object.fromEntries(Object.entries(styles).map(([k,v])=>[k,v.id])),collections:{primitives:primitives.collection.id,semantic:palette.id,dark:darkCollection?.id??null},modes:{light:palette.modes[0].modeId,dark:darkModeId},variables:Object.fromEntries(Object.entries(vars).map(([k,v])=>[k,v.id])),darkVariables:Object.fromEntries(Object.entries(darkVars).map(([k,v])=>[k,v.id])),numeric:Object.fromEntries(Object.entries(numeric).map(([k,v])=>[k,v.id])),allVariableIds:variableIds,components:{icons:Object.fromEntries(Object.entries(icons).map(([k,v])=>[k,v.id])),buttonSet:buttonSet.id,buttons:Object.fromEntries(buttonVariants.map(c=>[c.name,c.id])),cellSet:cellSet.id,cells:Object.fromEntries(cells.map(c=>[c.name,c.id])),navSet:navSet.id,navs:Object.fromEntries(navs.map(c=>[c.name,c.id]))},textStyles:styles.length,nodeCount:createdNodeIds.length,status:'foundations_created',libraryReuseDecision:'Brand-specific local components use project tokens; Material 3 assets were inspected and are not modified.'};

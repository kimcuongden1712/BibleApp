// Prepend FOUNDATIONS and SAMPLE from the local JSON state and fixture.
const createdNodeIds=[],mutatedNodeIds=[];
const page=await figma.getNodeByIdAsync(FOUNDATIONS.pageId);await figma.setCurrentPageAsync(page);
await Promise.all(Object.values(FOUNDATIONS.fonts).map(f=>figma.loadFontAsync(f)));
const section=await figma.getNodeByIdAsync(FOUNDATIONS.screenSectionId);
const vars=Object.fromEntries(await Promise.all(Object.entries(FOUNDATIONS.variables).map(async([k,id])=>[k,await figma.variables.getVariableByIdAsync(id)])));
const darkVars=Object.fromEntries(await Promise.all(Object.entries(FOUNDATIONS.darkVariables).map(async([k,id])=>[k,await figma.variables.getVariableByIdAsync(id)])));
const nums=Object.fromEntries(await Promise.all(Object.entries(FOUNDATIONS.numeric).map(async([k,id])=>[k,await figma.variables.getVariableByIdAsync(id)])));
const iconComps=Object.fromEntries(await Promise.all(Object.entries(FOUNDATIONS.components.icons).map(async([k,id])=>[k,await figma.getNodeByIdAsync(id)])));
const compIds=[...Object.values(FOUNDATIONS.components.buttons),...Object.values(FOUNDATIONS.components.cells),...Object.values(FOUNDATIONS.components.navs),FOUNDATIONS.components.buttonSet,FOUNDATIONS.components.cellSet,FOUNDATIONS.components.navSet];
const comps=Object.fromEntries(await Promise.all(compIds.map(async id=>[id,await figma.getNodeByIdAsync(id)])));
const styles=Object.fromEntries(await Promise.all(Object.entries(FOUNDATIONS.styles).map(async([k,id])=>[k,await figma.getStyleByIdAsync(id)])));
const jobs=[],screens={},targets={},screenRoots=[];let currentDark=false;
const keep=n=>{createdNodeIds.push(n.id);return n;};
function paint(key){return [figma.variables.setBoundVariableForPaint({type:'SOLID',color:{r:0,g:0,b:0}},'color',(currentDark&&darkVars[key])||vars[key])];}
function fill(n,key){n.fills=paint(key);}
function rad(n,key){for(const f of ['topLeftRadius','topRightRadius','bottomLeftRadius','bottomRightRadius'])n.setBoundVariable(f,nums[key]);}
function padding(n,l=0,t=l,r=l,b=t){n.paddingLeft=l;n.paddingTop=t;n.paddingRight=r;n.paddingBottom=b;for(const [key,value] of Object.entries({paddingLeft:l,paddingTop:t,paddingRight:r,paddingBottom:b}))if(nums[`space${value}`])n.setBoundVariable(key,nums[`space${value}`]);}
function col(parent,name,w=342,gap=12){const n=keep(figma.createAutoLayout('VERTICAL'));n.name=name;n.fills=[];n.itemSpacing=gap;n.resize(w,1);n.primaryAxisSizingMode='AUTO';parent.appendChild(n);return n;}
function row(parent,name,w=342,h=48,gap=8){const n=keep(figma.createAutoLayout('HORIZONTAL'));n.name=name;n.fills=[];n.resize(w,h);n.primaryAxisSizingMode='FIXED';n.counterAxisSizingMode='FIXED';n.counterAxisAlignItems='CENTER';n.itemSpacing=gap;parent.appendChild(n);return n;}
function tx(parent,name,value,style='body',key='textPrimary',width){const n=keep(figma.createText());n.name=name;const s=styles[style];n.fontName=s.fontName;n.fontSize=s.fontSize;n.lineHeight=s.lineHeight;n.characters=value;if(width)n.resize(width,s.fontSize*1.5);n.textAutoResize=width?'HEIGHT':'WIDTH_AND_HEIGHT';fill(n,key);parent.appendChild(n);jobs.push(n.setTextStyleIdAsync(s.id));return n;}
function flex(parent){const n=col(parent,'Flexible space',1,0);n.layoutSizingHorizontal='FILL';return n;}
function ic(parent,name,size=22){const n=keep(iconComps[name].createInstance());n.name=`Icon/${name}`;parent.appendChild(n);n.resize(size,size);return n;}
function iconButton(parent,name,purpose){const n=row(parent,purpose,44,44,0);n.primaryAxisAlignItems='CENTER';ic(n,name);return n;}
function property(setName,key){const id=FOUNDATIONS.components[setName];const s=comps[id];return Object.keys(s.componentPropertyDefinitions).find(k=>k.startsWith(key+'#'));}
function button(parent,label,kind='Primary',width=342,purpose=label){const c=comps[FOUNDATIONS.components.buttons[`Kind=${kind}, State=Default`]];const n=keep(c.createInstance());parent.appendChild(n);n.name=purpose;n.resize(width,48);n.setProperties({[property('buttonSet','Label')]:label});return n;}
function smallNumber(parent,label,active=false){const c=comps[FOUNDATIONS.components.cells[`Selected=${active?'True':'False'}`]];const n=keep(c.createInstance());parent.appendChild(n);n.setProperties({[property('cellSet','Label')]:String(label)});return n;}
function target(key,node){targets[key]=node.id;return node;}
function nav(phone,key,active='Đọc'){
  const n=row(phone,'Bottom navigation',390,84,0);padding(n,20,8,20,18);n.primaryAxisAlignItems='SPACE_BETWEEN';fill(n,'surface');
  for(const [label,icon] of [['Đọc','BookOpen'],['Tìm kiếm','Search'],['Đã lưu','Bookmark'],['Cài đặt','Settings']]){const c=comps[FOUNDATIONS.components.navs[`Selected=${label===active?'True':'False'}`]];const item=keep(c.createInstance());n.appendChild(item);item.name=`Tab/${label}`;item.resize(86,58);item.setProperties({[property('navSet','Label')]:label,[property('navSet','Icon')]:iconComps[icon].id});target(`${key}:tab:${label}`,item);}
}
function phone(key,label,dark=false){currentDark=dark;const idx=screenRoots.length;const f=keep(figma.createAutoLayout('VERTICAL'));f.name=label;f.resize(390,844);f.primaryAxisSizingMode='FIXED';f.counterAxisSizingMode='FIXED';f.clipsContent=true;f.cornerRadius=24;fill(f,'background');section.appendChild(f);f.x=24+(idx%4)*438;f.y=70+Math.floor(idx/4)*970;screenRoots.push(f);screens[key]=f.id;
  const title=tx(section,`Frame label/${key}`,label,'label','textPrimary',390);title.x=f.x;title.y=f.y-34;
  const status=row(f,'System status',390,28,8);padding(status,24,0);tx(status,'Time','9:41','caption');flex(status);tx(status,'Connectivity','LTE','caption');
  return f;
}
function header(f,key,title,back=false){const n=row(f,'App bar',390,72,8);padding(n,24,8);if(back)target(`${key}:back`,iconButton(n,'ArrowLeft','Quay lại'));const t=tx(n,'Title',title,title==='Ngôi lời'?'brand':'title','textPrimary',back?250:280);if(!back){flex(n);target(`${key}:appearance`,iconButton(n,'Type','Hiển thị'));}return n;}
function view(f,name='Scrollable content'){const n=keep(figma.createAutoLayout('VERTICAL'));n.name=name;n.resize(390,400);n.fills=[];n.primaryAxisSizingMode='FIXED';n.counterAxisSizingMode='FIXED';n.clipsContent=true;n.overflowDirection='VERTICAL';f.appendChild(n);n.layoutSizingVertical='FILL';return n;}
function divider(parent){const n=keep(figma.createRectangle());n.name='Divider';n.resize(342,1);fill(n,'divider');parent.appendChild(n);return n;}
const gen=SAMPLE.chapters.find(c=>c.bookName==='Sáng Thế Ký'&&c.chapter===1),gen2=SAMPLE.chapters.find(c=>c.bookName==='Sáng Thế Ký'&&c.chapter===2),psalm=SAMPLE.chapters.find(c=>c.bookName==='Thi Thiên'),john=SAMPLE.chapters.find(c=>c.bookName==='Giăng');
function reference(f,key,ch){const n=row(f,'Reading reference',390,58,8);padding(n,24,0);const p=row(n,'Select book chapter',196,44,4);rad(p,'radius12');fill(p,'surfaceSubtle');padding(p,12,0);tx(p,'Reference',`${ch.bookName} ${ch.chapter}`,'label');ic(p,'ChevronDown',16);target(`${key}:picker`,p);flex(n);tx(n,'Offline','Đọc offline','caption','textSecondary');}
function verse(parent,key,v,selected=false){const r=row(parent,`Verse/${v.number}`,342,30,12);r.primaryAxisSizingMode='AUTO';r.counterAxisSizingMode='AUTO';r.counterAxisAlignItems='MIN';if(selected){fill(r,'selectedSurface');rad(r,'radius8');padding(r,8,8);}
  const number=tx(r,'Verse number',String(v.number),'caption','textSecondary',18);const t=tx(r,'Verse text',v.text,'reading','textPrimary',selected?284:312);t.layoutSizingHorizontal='FIXED';target(`${key}:verse:${v.number}`,r);return r;}
function chapterFooter(f,key,ch){const r=row(f,'Chapter navigation',390,62,8);padding(r,24,6);const prev=iconButton(r,'ChevronLeft','Chương trước');target(`${key}:prev`,prev);flex(r);tx(r,'Chapter position',`Chương ${ch.chapter}`,'label','textSecondary');flex(r);target(`${key}:next`,iconButton(r,'ChevronRight','Chương sau'));if(ch.chapter===1)prev.opacity=.35;}
function reader(key,label,{ch=gen,dark=false,selected=false,saved=false,limit}={}){
  const f=phone(key,label,dark);header(f,key,'Ngôi lời');reference(f,key,ch);const v=view(f);const c=col(v,'Reading content',390,24);padding(c,24,24);
  const h=col(c,'Chapter heading',342,8);tx(h,'Book name',ch.bookName.toUpperCase(),'caption','textSecondary');tx(h,'Chapter title',`Chương ${ch.chapter}`,'chapter');tx(h,'Section title',ch.title,'label');
  if(saved){const b=row(c,'Saved confirmation',342,34,8);ic(b,'Check',18);tx(b,'Confirmation','Đã lưu dấu trang','label','primary');}
  for(const item of ch.verses.slice(0,limit||ch.verses.length))verse(c,key,item,selected&&item.number===1);
  if(selected){const action=row(f,'Verse actions',390,68,8);padding(action,24,10);target(`${key}:save`,button(action,'Lưu dấu trang','Primary',342,'Lưu dấu trang'));}
  chapterFooter(f,key,ch);nav(f,key,'Đọc');return f;
}
reader('reader','01 · Đọc Kinh Thánh');
function sheetPhone(key,label,step){const f=reader(key,label,{limit:3});const scrim=keep(figma.createRectangle());scrim.name='Overlay scrim';f.appendChild(scrim);scrim.layoutPositioning='ABSOLUTE';scrim.resize(390,844);scrim.x=0;scrim.y=0;scrim.fills=[{type:'SOLID',color:{r:0,g:0,b:0},opacity:.26}];
  const sh=col(f,'Select passage bottom sheet',390,16);sh.layoutPositioning='ABSOLUTE';sh.resize(390,640);sh.primaryAxisSizingMode='FIXED';sh.x=0;sh.y=204;fill(sh,'surface');sh.topLeftRadius=28;sh.topRightRadius=28;padding(sh,24,12,24,24);
  const handle=keep(figma.createRectangle());handle.name='Drag handle';handle.resize(36,4);fill(handle,'divider');handle.cornerRadius=2;sh.appendChild(handle);handle.layoutAlign='CENTER';
  const top=row(sh,'Sheet header',342,44,8);if(step>1)target(`${key}:backStep`,iconButton(top,'ArrowLeft','Bước trước'));tx(top,'Sheet title','Chọn đoạn','title','textPrimary',step>1?202:246);flex(top);target(`${key}:close`,iconButton(top,'X','Đóng'));
  const breadcrumb=row(sh,'Steps',342,28,12);['Sách','Chương','Câu'].forEach((s,i)=>{tx(breadcrumb,`Step/${s}`,s,'label',i===step-1?'primary':'textSecondary');if(i<2)ic(breadcrumb,'ChevronRight',14);});
  return {f,sh};}
{
  const {sh}=sheetPhone('books','02 · Chọn sách',1);const hint=tx(sh,'Prompt','Bạn muốn đọc sách nào?','body','textSecondary',342);
  const list=col(sh,'Book list',342,4);for(const b of [SAMPLE.books[0],SAMPLE.books.find(b=>b.name==='Thi Thiên'),SAMPLE.books.find(b=>b.name==='Giăng')]){const r=row(list,`Book/${b.name}`,342,64,12);ic(r,'BookOpen',20);const c=col(r,'Book label',258,2);tx(c,'Book name',b.name,'body');tx(c,'Chapter count',`${b.chapters} chương`,'caption','textSecondary');target(`books:${b.id}`,r);ic(r,'ChevronRight',18);divider(list);}
}
{
  const {sh}=sheetPhone('chapters','03 · Chọn chương',2);tx(sh,'Selected book','Sáng Thế Ký','body','textSecondary');const grid=col(sh,'Chapter grid',342,8);for(let start=1;start<=30;start+=5){const r=row(grid,`Chapter row/${start}`,342,48,16);for(let n=start;n<start+5;n++)target(`chapters:${n}`,smallNumber(r,n,n===1));}
}
{
  const {sh}=sheetPhone('verses','04 · Chọn câu',3);tx(sh,'Selected chapter','Sáng Thế Ký · Chương 1','body','textSecondary');const grid=col(sh,'Verse grid',342,8);for(let start=1;start<=31;start+=5){const r=row(grid,`Verse row/${start}`,342,48,16);for(let n=start;n<=Math.min(31,start+4);n++)target(`verses:${n}`,smallNumber(r,n,n===1));}
}
function searchBase(key,label,query){const f=phone(key,label);header(f,key,'Tìm kiếm');const v=view(f);const c=col(v,'Search content',390,20);padding(c,24,16);const field=row(c,'Search field',342,54,12);rad(field,'radius12');fill(field,'surfaceSubtle');padding(field,16,0);ic(field,'Search',20);tx(field,'Query',query||'Địa chỉ hoặc từ khóa','body',query?'textPrimary':'textSecondary',252);target(`${key}:query`,field);const toggle=row(c,'Search accent option',342,28,8);ic(toggle,'Check',18);tx(toggle,'Accent mode','Không phân biệt dấu','label','textSecondary');nav(f,key,'Tìm kiếm');return {f,c};}
function result(parent,key,ch,n){const c=col(parent,`Result/${ch.bookName}/${n}`,342,8);const v=ch.verses.find(v=>v.number===n);tx(c,'Reference',`${ch.bookName} ${ch.chapter}:${n}`,'label','primary');tx(c,'Excerpt',v.text,'body','textPrimary',342);target(key,c);divider(parent);}
{
  const {c}=searchBase('search','05 · Kết quả tìm kiếm','ánh sáng');tx(c,'Result count','3 kết quả','caption','textSecondary');result(c,'search:result1',gen,3);result(c,'search:result2',john,4);result(c,'search:result3',john,5);const tips=col(c,'Reference example',342,8);tx(tips,'Example label','Tìm nhanh theo địa chỉ','label');target('search:example',button(tips,'Sáng Thế Ký 1:1','Secondary'));target('search:invalidExample',button(tips,'Thử địa chỉ không hợp lệ','Ghost'));
}
{
  const f=phone('saved','06 · Dấu trang');header(f,'saved','Đã lưu');const v=view(f);const c=col(v,'Saved content',390,20);padding(c,24,16);tx(c,'Saved count','2 dấu trang','caption','textSecondary');
  for(const [ch,n,key] of [[gen,3,'saved:gen'],[psalm,1,'saved:psalm']]){const r=col(c,`Saved/${ch.bookName}/${n}`,342,10);const top=row(r,'Reference row',342,28,8);ic(top,'Bookmark',18);tx(top,'Reference',`${ch.bookName} ${ch.chapter}:${n}`,'label','primary');flex(top);target(`${key}:delete`,iconButton(top,'Trash2','Bỏ dấu trang'));tx(r,'Excerpt',ch.verses.find(v=>v.number===n).text,'body','textPrimary',342);target(key,r);divider(c);}
  nav(f,'saved','Đã lưu');
}
{
  const f=phone('appearance','07 · Hiển thị');header(f,'appearance','Hiển thị',true);const v=view(f);const c=col(v,'Appearance controls',390,28);padding(c,24,20);const preview=col(c,'Reading preview',342,12);padding(preview,16,20);rad(preview,'radius16');fill(preview,'surface');tx(preview,'Preview label','XEM TRƯỚC','caption','textSecondary');tx(preview,'Preview text',gen.verses[0].text,'reading','textPrimary',310);
  const size=col(c,'Font size',342,12);tx(size,'Label','Cỡ chữ','label');const controls=row(size,'Size controls',342,48,12);target('appearance:smaller',iconButton(controls,'Minus','Giảm cỡ chữ'));const sizeLabel=tx(controls,'Size value','20','title');flex(controls);target('appearance:larger',iconButton(controls,'Plus','Tăng cỡ chữ'));divider(c);
  tx(c,'Theme label','Giao diện','label');const themes=row(c,'Theme choices',342,48,8);target('appearance:light',button(themes,'Sáng','Primary',108));target('appearance:dark',button(themes,'Tối','Secondary',108));target('appearance:system',button(themes,'Hệ thống','Secondary',110));tx(c,'Support','Lựa chọn được lưu trên thiết bị.','caption','textSecondary',342);target('appearance:done',button(c,'Tiếp tục đọc'));
  nav(f,'appearance','Cài đặt');
}
reader('dark','08 · Đọc trong giao diện tối',{dark:true});
{
  const {c}=searchBase('emptySearch','09 · Tìm kiếm không có kết quả','từ khóa chưa có');const emp=col(c,'Empty search',342,16);padding(emp,0,60);ic(emp,'Search',36);tx(emp,'Title','Chưa tìm thấy kết quả','title','textPrimary',342);tx(emp,'Description','Thử đổi từ khóa hoặc kiểm tra tên sách, chương và câu.','body','textSecondary',342);target('emptySearch:clear',button(emp,'Đổi từ khóa','Secondary'));
}
{
  const f=phone('emptySaved','10 · Chưa có dấu trang');header(f,'emptySaved','Đã lưu');const v=view(f);const c=col(v,'Empty bookmarks',390,16);padding(c,24,84);ic(c,'Bookmark',40);tx(c,'Title','Giữ lại những câu bạn muốn đọc lại','title','textPrimary',342);tx(c,'Description','Chạm một câu khi đọc để lưu dấu trang.','body','textSecondary',342);target('emptySaved:read',button(c,'Bắt đầu đọc'));nav(f,'emptySaved','Đã lưu');
}
function settings(key='settings',label='11 · Cài đặt'){const f=phone(key,label);header(f,key,'Cài đặt');const v=view(f);const c=col(v,'Settings content',390,28);padding(c,24,20);tx(c,'Intro','Đọc theo cách của bạn','body','textSecondary',342);
  const group=col(c,'Settings list',342,4);for(const [icon,name,sub,targetKey] of [['Type','Hiển thị','Cỡ chữ và giao diện','appearance'],['Info','Thông tin nội dung','Nguồn và bản dịch','info'],['Bookmark','Dữ liệu cá nhân','Dấu trang trên thiết bị','data']]){const r=row(group,`Settings/${name}`,342,80,12);ic(r,icon,22);const desc=col(r,'Label and supporting text',260,3);tx(desc,'Label',name,'body');tx(desc,'Supporting',sub,'caption','textSecondary');ic(r,'ChevronRight',18);target(`${key}:${targetKey}`,r);divider(group);}
  const note=col(c,'Data note',342,12);tx(note,'Data title','Dữ liệu của bạn','label');tx(note,'Data explanation','Dấu trang và vị trí đọc được lưu trên thiết bị. Hãy giữ lại dữ liệu trước khi đổi máy hoặc gỡ ứng dụng.','body','textSecondary',342);target(`${key}:delete`,button(note,'Xóa dữ liệu cá nhân','Ghost'));tx(c,'App identity','Ngôi lời: Bible Kinh Thánh','caption','textSecondary',342);nav(f,key,'Cài đặt');return f;}
settings();
{
  const f=phone('info','12 · Thông tin nội dung');header(f,'info','Thông tin',true);const v=view(f);const c=col(v,'Content information',390,24);padding(c,24,20);ic(c,'BookOpen',36);tx(c,'Edition name','Kinh Thánh tiếng Việt','chapter','textPrimary',342);
  for(const [label,value] of [['Nguồn văn bản','PDF đã cung cấp'],['Bản dịch / ấn bản','Thông tin đang được xác minh'],['Khả năng đọc','Nội dung có sẵn trên thiết bị'],['Quyền sử dụng','Thông tin được hoàn thiện trước phát hành']]){const r=col(c,`Info/${label}`,342,6);tx(r,'Label',label,'caption','textSecondary');tx(r,'Value',value,'body','textPrimary',342);divider(c);}target('info:read',button(c,'Về màn hình đọc','Secondary'));nav(f,'info','Cài đặt');
}
{
  const {c}=searchBase('invalid','13 · Địa chỉ chưa hợp lệ','Sáng Thế Ký 99:1');const error=col(c,'Invalid reference',342,12);padding(error,16,20);fill(error,'errorSurface');rad(error,'radius12');ic(error,'CircleAlert',24);tx(error,'Error title','Địa chỉ này chưa hợp lệ','label','error',310);tx(error,'Error explanation','Kiểm tra lại tên sách, chương và câu.','body','textPrimary',310);target('invalid:fix',button(c,'Chọn đoạn trong Kinh Thánh','Secondary'));target('invalid:backSearch',button(c,'Sửa địa chỉ','Ghost'));
}
{
  const f=settings('delete','14 · Xác nhận xóa dữ liệu');const scrim=keep(figma.createRectangle());f.appendChild(scrim);scrim.name='Dialog scrim';scrim.layoutPositioning='ABSOLUTE';scrim.resize(390,844);scrim.x=0;scrim.y=0;scrim.fills=[{type:'SOLID',color:{r:0,g:0,b:0},opacity:.32}];
  const dialog=col(f,'Confirm delete dialog',342,20);dialog.layoutPositioning='ABSOLUTE';dialog.x=24;dialog.y=246;fill(dialog,'surface');padding(dialog,24,24);rad(dialog,'radius16');tx(dialog,'Title','Xóa dữ liệu cá nhân?','title','textPrimary',294);tx(dialog,'Message','Dấu trang và vị trí đọc trên thiết bị sẽ bị xóa. Nội dung Kinh Thánh vẫn được giữ.','body','textSecondary',294);target('delete:cancel',button(dialog,'Hủy','Secondary',294));target('delete:confirm',button(dialog,'Xóa dữ liệu','Destructive',294));
}
{
  const f=phone('error','15 · Nội dung cần khôi phục');header(f,'error','Ngôi lời');const v=view(f);const c=col(v,'Content error',390,20);padding(c,24,72);ic(c,'CircleAlert',40);tx(c,'Title','Chưa thể mở nội dung','title','textPrimary',342);tx(c,'Description','Dữ liệu trên thiết bị cần được khôi phục. Dấu trang của bạn vẫn được giữ.','body','textSecondary',342);target('error:retry',button(c,'Thử lại'));target('error:info',button(c,'Xem thông tin','Secondary'));nav(f,'error','Đọc');
}
reader('verseAction','16 · Lưu một câu',{selected:true,limit:6});
reader('savedReader','17 · Đã lưu dấu trang',{saved:true});
reader('nextChapter','18 · Tiếp tục chương kế',{ch:gen2});
reader('psalm','19 · Mở lại câu đã lưu',{ch:psalm});
reader('john','20 · Mở kết quả tìm kiếm',{ch:john});
await Promise.all(jobs);
if(!FOUNDATIONS.modes.dark){const aliases=new Map(Object.keys(FOUNDATIONS.variables).map(k=>[FOUNDATIONS.variables[k],darkVars[k]]));for(const root of screenRoots.filter(n=>n.id===screens.dark)){for(const n of [root,...root.findAll(()=>true)]){for(const field of ['fills','strokes'])if(field in n&&Array.isArray(n[field])){n[field]=n[field].map(p=>{const variable=p.boundVariables?.color&&aliases.get(p.boundVariables.color.id);return variable?figma.variables.setBoundVariableForPaint(p,'color',variable):p;});}}}}
section.resizeWithoutConstraints(1800,4940);mutatedNodeIds.push(section.id);
const allCreated=[...new Set([...createdNodeIds,...screenRoots.flatMap(f=>f.findAll(()=>true).map(n=>n.id))])];
return {createdNodeIds:allCreated,mutatedNodeIds,screens,targets,pageId:page.id,sectionId:section.id,screenCount:screenRoots.length,frameBounds:screenRoots.map(f=>({id:f.id,name:f.name,width:f.width,height:f.height,children:f.children.length})),textCount:screenRoots.reduce((n,f)=>n+f.findAllWithCriteria({types:['TEXT']}).length,0),instanceCount:screenRoots.reduce((n,f)=>n+f.findAllWithCriteria({types:['INSTANCE']}).length,0),status:'screens_created',prototypeLimitations:'Native Figma click-through uses curated sample states; live text search is in the separate interactive HTML prototype.'};

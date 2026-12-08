// Prepend FOUNDATIONS and SCREENS state returned by earlier native writes.
const createdNodeIds=[],mutatedNodeIds=[];
const page=await figma.getNodeByIdAsync(FOUNDATIONS.pageId);await figma.setCurrentPageAsync(page);
await Promise.all(Object.values(FOUNDATIONS.fonts).map(f=>figma.loadFontAsync(f)));
const section=await figma.getNodeByIdAsync(SCREENS.sectionId);
const allTexts=section.findAllWithCriteria({types:['TEXT']});
for(const t of allTexts){if(t.width>=80 && t.layoutSizingHorizontal==='FIXED'){t.textAutoResize='HEIGHT';if(t.parent&&'layoutMode' in t.parent&&t.parent.layoutMode!=='NONE')t.layoutSizingVertical='HUG';mutatedNodeIds.push(t.id);}}
for(const id of Object.values(FOUNDATIONS.components.cells)){const c=await figma.getNodeByIdAsync(id);c.primaryAxisSizingMode='FIXED';c.counterAxisSizingMode='FIXED';c.resize(52,48);mutatedNodeIds.push(c.id);}
for(const id of Object.values(FOUNDATIONS.components.navs)){const c=await figma.getNodeByIdAsync(id);c.primaryAxisSizingMode='FIXED';c.counterAxisSizingMode='FIXED';c.resize(86,58);mutatedNodeIds.push(c.id);}
const ids={...SCREENS.screens},targets={...SCREENS.targets};
const removedNodeIds=[];
// A single saved fixture keeps the click-through remove action consistent.
const savedScreen=await figma.getNodeByIdAsync(ids.saved);
const extraSavedRow=await figma.getNodeByIdAsync(targets['saved:psalm']);
if(extraSavedRow){const parent=extraSavedRow.parent;const idx=parent.children.indexOf(extraSavedRow);const following=parent.children[idx+1];if(following&&following.name==='Divider'){removedNodeIds.push(following.id);following.remove();}removedNodeIds.push(extraSavedRow.id,...extraSavedRow.findAll(()=>true).map(n=>n.id));extraSavedRow.remove();}
delete targets['saved:psalm'];delete targets['saved:psalm:delete'];
for(const n of savedScreen.findAllWithCriteria({types:['TEXT']})){if(n.name==='Saved count'){n.characters='1 dấu trang';mutatedNodeIds.push(n.id);}if(n.name==='Reference'&&n.characters==='Sáng Thế Ký 1:3'){n.characters='Sáng Thế Ký 1:1';mutatedNodeIds.push(n.id);}if(n.name==='Excerpt'){n.characters=SAMPLE.chapters[0].verses[0].text;n.textAutoResize='HEIGHT';mutatedNodeIds.push(n.id);}}
const reader=await figma.getNodeByIdAsync(ids.reader);
for(const [key,name,size,line,x] of [['large','21 · Đọc chữ lớn',24,41,24],['small','22 · Đọc chữ nhỏ',18,31,462]]){
  const clone=reader.clone();section.appendChild(clone);clone.name=name;clone.x=x;clone.y=4920;ids[key]=clone.id;createdNodeIds.push(clone.id,...clone.findAll(()=>true).map(n=>n.id));
  for(const t of clone.findAllWithCriteria({types:['TEXT']}).filter(t=>t.name==='Verse text')){t.fontSize=size;t.lineHeight={unit:'PIXELS',value:line};t.textAutoResize='HEIGHT';t.layoutSizingVertical='HUG';}
  const label=figma.createText();label.fontName=FOUNDATIONS.fonts.medium;label.characters=name;label.fontSize=14;label.lineHeight={unit:'PIXELS',value:20};label.textAutoResize='WIDTH_AND_HEIGHT';section.appendChild(label);label.x=x;label.y=4886;createdNodeIds.push(label.id);
  const pick=clone.findOne(n=>n.name==='Select book chapter');if(pick)targets[`${key}:picker`]=pick.id;
  const appearance=clone.findOne(n=>n.name==='Hiển thị');if(appearance)targets[`${key}:appearance`]=appearance.id;
  for(const n of clone.findAllWithCriteria({types:['INSTANCE']}).filter(n=>n.name.startsWith('Tab/')))targets[`${key}:tab:${n.name.slice(4)}`]=n.id;
  for(const n of clone.findAllWithCriteria({types:['FRAME']}).filter(n=>n.name.startsWith('Verse/')))targets[`${key}:verse:${n.name.slice(6)}`]=n.id;
}
const links=[];
function link(key,to){if(!targets[key]||!ids[to])return;links.push({sourceId:targets[key],destinationId:ids[to],key,to});}
const toScreen={'Đọc':'reader','Tìm kiếm':'search','Đã lưu':'saved','Cài đặt':'settings'};
for(const key of Object.keys(targets)){
  if(key.includes(':tab:'))link(key,toScreen[key.split(':tab:')[1]]);
  if(key.endsWith(':picker'))link(key,'books');
  if(key.endsWith(':appearance'))link(key,'appearance');
  if(key.includes(':verse:'))link(key,'verseAction');
  if(key.endsWith(':next'))link(key,'nextChapter');
  if(key.endsWith(':prev')&&key.startsWith('nextChapter:'))link(key,'reader');
}
for(const key of Object.keys(targets).filter(k=>k.startsWith('books:')))link(key,key==='books:source-book-001'?'chapters':key==='books:source-book-019'?'psalm':'john');
for(const key of Object.keys(targets).filter(k=>k.startsWith('chapters:')))link(key,key==='chapters:2'?'nextChapter':'verses');
for(const key of Object.keys(targets).filter(k=>k.startsWith('verses:')))link(key,'reader');
for(const key of ['books','chapters','verses'])link(`${key}:close`,'reader');
link('chapters:backStep','books');link('verses:backStep','chapters');
link('search:result1','reader');link('search:result2','john');link('search:result3','john');link('search:example','reader');link('search:invalidExample','invalid');link('search:query','emptySearch');
link('emptySearch:clear','search');link('emptySearch:query','search');link('invalid:fix','books');link('invalid:backSearch','search');link('invalid:query','search');
link('saved:gen','savedReader');link('saved:psalm','psalm');link('saved:gen:delete','emptySaved');link('saved:psalm:delete','emptySaved');link('emptySaved:read','reader');
link('appearance:back','reader');link('appearance:done','reader');link('appearance:light','reader');link('appearance:dark','dark');link('appearance:system','reader');link('appearance:larger','large');link('appearance:smaller','small');
for(const key of ['settings','delete']){link(`${key}:appearance`,'appearance');link(`${key}:info`,'info');link(`${key}:data`,'saved');link(`${key}:delete`,'delete');}
link('info:back','settings');link('info:read','reader');link('delete:cancel','settings');link('delete:confirm','emptySaved');link('error:retry','reader');link('error:info','info');link('verseAction:save','savedReader');
// Avoid duplicate sources. The last mapping is the intended destination.
let unique=[...new Map(links.map(l=>[l.sourceId,l])).values()];
let nodes=await Promise.all(unique.map(l=>figma.getNodeByIdAsync(l.sourceId)));
const validIndices=[];nodes.forEach((n,i)=>{let p=n,top=null;while(p&&p.type!=='PAGE'){if(p.type==='FRAME')top=p;p=p.parent;}if(top&&top.id!==unique[i].destinationId)validIndices.push(i);});
unique=validIndices.map(i=>unique[i]);nodes=validIndices.map(i=>nodes[i]);
await Promise.all(unique.map((l,i)=>nodes[i].setReactionsAsync([{trigger:{type:'ON_CLICK'},actions:[{type:'NODE',destinationId:l.destinationId,navigation:'NAVIGATE',transition:{type:'DISSOLVE',easing:{type:'EASE_OUT'},duration:.12},resetScrollPosition:true}]}])));
mutatedNodeIds.push(...unique.map(l=>l.sourceId));
page.flowStartingPoints=[{nodeId:ids.reader,name:'Đọc offline · MVP'},{nodeId:ids.emptySaved,name:'Lần đầu chưa có dấu trang'},{nodeId:ids.error,name:'Khôi phục nội dung'}];mutatedNodeIds.push(page.id);
section.resizeWithoutConstraints(1800,5910);mutatedNodeIds.push(section.id);
const sampleText=await figma.getNodeByIdAsync('3:39');
return {createdNodeIds:[...new Set(createdNodeIds)],mutatedNodeIds:[...new Set(mutatedNodeIds)],removedNodeIds,screens:ids,reactionCount:unique.length,screenCount:Object.keys(ids).length,sectionId:section.id,pageId:page.id,textReflowEvidence:{id:sampleText.id,width:sampleText.width,height:sampleText.height,textAutoResize:sampleText.textAutoResize,layoutSizingVertical:sampleText.layoutSizingVertical},status:'prototype_linked_and_layout_fixed'};

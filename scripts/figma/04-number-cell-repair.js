// Focused repair for existing instances only. No new file, session or nodes.
// Must be invoked through use_figma with figma-use loaded and the existing session.
const page=await figma.getNodeByIdAsync('0:1');
await figma.setCurrentPageAsync(page);
await Promise.all([{family:'Inter',style:'Regular'},{family:'Inter',style:'Medium'},{family:'Noto Serif',style:'Regular'}].map(f=>figma.loadFontAsync(f)));
const section=await figma.getNodeByIdAsync('2:229');
const instances=section.findAllWithCriteria({types:['INSTANCE']});
const main=await Promise.all(instances.map(n=>n.getMainComponentAsync()));
const changed=[];
instances.forEach((node,i)=>{
  if(main[i]&&['2:206','2:208'].includes(main[i].id)){
    node.resize(52,48);
    node.layoutSizingHorizontal='FIXED';
    node.layoutSizingVertical='FIXED';
    changed.push(node.id);
  }
});
const cells=instances.filter((node,i)=>main[i]&&['2:206','2:208'].includes(main[i].id));
return {mutatedNodeIds:changed,count:changed.length,bounds:cells.map(n=>({id:n.id,width:n.width,height:n.height})),minimumWidth:Math.min(...cells.map(n=>n.width)),minimumHeight:Math.min(...cells.map(n=>n.height))};

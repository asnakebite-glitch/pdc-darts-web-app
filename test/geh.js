// Seite wechseln wie ein Mensch: obere Leiste, untere Leiste oder „Mehr“
module.exports=async(p,v)=>{for(const s of['#top','#tabs']){const l=p.locator(`${s} a[href="#${v}"]`);if(await l.count()&&await l.isVisible())return l.click()}await p.click('#mehr');await p.click(`#more a[href="#${v}"]`)};

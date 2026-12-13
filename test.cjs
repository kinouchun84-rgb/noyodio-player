const assert = require('node:assert/strict');
const code = require('node:fs').readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0];
const elements={}, memory=new Map();
const localStorage={getItem:k=>memory.get(k),setItem:(k,v)=>memory.set(k,v),removeItem:k=>memory.delete(k)};
function element(){
  return {children:[],append(v){this.children.push(v)},replaceChildren(){this.children=[]},
    play:async()=>{},pause(){},load(){this.currentTime=0;this.readyState=0},removeAttribute(){},
    setAttribute(){},addEventListener(){},duration:10};
}
const document={querySelector:k=>elements[k]??=element(),createElement:element,addEventListener(){}};
const window={addEventListener(){}};
eval(code);
const v=elements.video, input=elements['#files'];
input.files=['10.mp4','2.mp4'].map(name=>Object.assign(new Blob(['test']),{name,lastModified:42}));
input.onchange();
assert.equal(elements['#title'].textContent,'2.mp4');
elements['#speed'].onclick();
assert.equal(v.playbackRate,1.25);
v.readyState=4;v.currentTime=3;
elements['#next'].onclick();
assert.equal(elements['#title'].textContent,'10.mp4');
elements['#prev'].onclick();
v.currentSrc=v.src; v.onloadedmetadata();
assert.equal(v.currentTime,3);
v.ended=true;v.onended();
assert.equal(elements['#title'].textContent,'10.mp4');
assert.equal(memory.size,0);
elements['#clear'].onclick();
assert.equal(elements['#queue'].children.length,0);
console.log('Player logic passed');

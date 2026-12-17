// ---------- data ----------
const STEPS=[['equil','Tubes warmed in the water bath first','The starch and amylase are left in the water bath for 5 minutes so they are at the set temperature before they are mixed. Otherwise the reaction would start at room temperature.'],
 ['iodine','Iodine added to the spotting tile','Each well holds a drop of iodine. Iodine turns blue-black when starch is present, and stays orange-brown once all the starch has been broken down.'],
 ['mix','Mixed and stopwatch started','The stopwatch is started the moment the amylase is added to the starch, so every temperature is timed from the same point.'],
 ['sample','Sampled every 30 s until no starch was left','A drop of the mixture goes into a new well every 30 s. The end point is the first well that stays orange-brown: all the starch has been hydrolysed to maltose. The pipette is rinsed between samples and the same volume is used each time.'],
 ['temps','Repeated at 20, 30, 40, 50 and 60 °C','Only the temperature is changed. The starch and amylase concentrations, the volumes and the pH (a buffer) are kept the same so it is a fair test. Repeats at each temperature give a mean and make the results more reliable.'],
 ['rate','Rates calculated','Rate = 1000 ÷ time taken. A shorter time means a faster rate. At 60 °C there was no end point, so the rate is 0.'],
 ['opt','Optimum temperature found','The rate rises up to about 40 °C because the enzyme and substrate molecules have more kinetic energy and collide more often, forming more enzyme–substrate complexes. Above the optimum, bonds holding the tertiary structure break, the active site changes shape and the enzyme is denatured.'],
 ['col','Colorimeter readings taken','A colorimeter measures how much light the blue-black starch–iodine colour absorbs. As the amylase breaks down the starch, the absorbance falls. It gives a number instead of judging colours by eye, so it is more objective.'],
 ['beads','Enzyme immobilised in alginate beads','Dripping sodium alginate mixed with the enzyme into calcium chloride traps the enzyme in jelly beads. Immobilised enzymes can be reused, are more stable at higher temperatures and pH, and do not contaminate the product.']];
const TEMPS=[20,30,40,50,60],TIME={20:300,30:180,40:90,50:150,60:null};// time to end point (s); 60 °C: no end point (denatured)
const RATE=t=>TIME[t]?1000/TIME[t]:0;
const ABS=[[0,1.20],[1,0.86],[2,0.55],[3,0.31],[4,0.14],[5,0.06]];
const QS=[["Why are the starch and amylase left in the water bath for 5 minutes before mixing?",["So they are at the set temperature before the reaction starts","So the amylase can multiply","So the iodine works better"],0],
 ["Why does the rate fall above about 40 °C?",["Bonds in the tertiary structure break, the active site changes shape and the enzyme is denatured","The enzyme runs out of energy","The starch turns into iodine"],0],
 ["At 30 °C the time to the end point was 180 s. What is the rate (1000 ÷ time)?",["5.6","0.18","180"],0],
 ["Which of these must be kept the same in this investigation?",["The concentration of amylase","The temperature","The time taken to reach the end point"],0],
 ["Why is a colorimeter better than judging the colour by eye?",["It gives a quantitative, objective reading","It makes the reaction faster","It stops the enzyme being denatured"],0],
 ["Give one advantage of using an immobilised enzyme.",["It can be reused and does not contaminate the product","It always works faster than a free enzyme","It does not need a substrate"],0]];
QS.forEach(q=>{const right=q[1][q[2]],o=[...q[1]];for(let i=o.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}q[1]=o;q[2]=o.indexOf(right)});// shuffle answer order each visit
// ---------- state ----------
let st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,run:0,res:{},rates:null,done:{},busy:0};
const saved=window.claude?.hot?.data;if(saved&&saved.phase)Object.assign(st,saved,{busy:0});
window.claude?.hot?.snapshot?.(()=>({coat:st.coat,gog:st.gog,glo:st.glo,phase:st.phase,a:st.a,b:st.b,run:st.run,res:st.res,done:st.done}));

// ---------- data ----------
const STEPS=[['line','Pencil origin line drawn 2 cm from the bottom','Pencil is used because graphite does not dissolve in the solvent, so the line stays put. Ink would dissolve and run up the paper. You held the paper only by its top edge, wearing gloves, because amino acids from your skin would show up as extra spots.'],
 ['spot','Samples spotted on the line','A fine capillary tube makes small, concentrated spots. Each spot is left to dry before more is added, so it stays small. Large spots spread out and overlap.'],
 ['tank','Paper stood in the tank and lid put on','The solvent must be below the origin line, otherwise the amino acids would dissolve into the solvent in the tank instead of moving up the paper. The lid keeps the air in the tank saturated with solvent vapour, so the solvent does not evaporate from the paper.'],
 ['run','Solvent ran up the paper','The solvent moves up the paper by capillary action. Each amino acid moves a different distance, depending on how soluble it is in the solvent and how strongly it sticks to the paper.'],
 ['front','Solvent front marked in pencil','The paper is taken out before the solvent reaches the top, and the solvent front is marked straight away, because it evaporates and disappears. You need it to work out Rf values.'],
 ['spray','Sprayed with ninhydrin in the fume cupboard','Amino acids are colourless, so ninhydrin is sprayed on to show them. Ninhydrin is toxic and an irritant, so it is sprayed in a fume cupboard while wearing gloves and goggles.'],
 ['heat','Heated in the drying oven','Heating to about 100 °C for a few minutes speeds up the reaction between ninhydrin and the amino acids, so purple spots appear.'],
 ['circle','Spots circled in pencil','The spots are circled straight away because the colour fades over time. Pencil again, so nothing runs or smudges.'],
 ['measure','Distances measured','Measure from the origin line to the centre of each spot, and from the origin line to the solvent front.'],
 ['rf','Rf values calculated','Rf = distance moved by the spot ÷ distance moved by the solvent front. It is always less than 1 and has no units.'],
 ['ident','Amino acids identified','Match the Rf values of the unknown spots with the known amino acids, which were run on the same paper in the same solvent.']];
// chromatogram (paper 11 × 15.4 cm, 40 px per cm on the texture)
const PX=40,PW=11,PH=15.4,ORIG=2,FRONT=8.0;
const LANES=[['A','glycine',2,[2.1]],['B','leucine',4.33,[5.84]],['C','lysine',6.67,[1.12]],['U','unknown mixture',9,[2.1,5.84]]];
const AA_RF={glycine:.26,leucine:.73,lysine:.14};
const QS=[["Why is the origin line drawn in pencil and not ink?",["Graphite does not dissolve in the solvent, but ink would dissolve and run up the paper","Pencil is easier to see after spraying","Ink reacts with ninhydrin"],0],
 ["Why must the solvent level be below the origin line?",["So the amino acids do not dissolve into the solvent in the tank","So the paper does not fall over","So the solvent front is easier to see"],0],
 ["Why is the paper only held by its top edge, wearing gloves?",["Amino acids from skin would contaminate the paper and give extra spots","To stop the paper tearing","To keep the paper warm"],0],
 ["Why is ninhydrin sprayed in a fume cupboard?",["It is toxic and an irritant, so its vapour must not be breathed in","It has to be kept at 100 °C","It reacts with oxygen in the air"],0],
 ["Why is a lid put on the chromatography tank?",["To keep the air saturated with solvent vapour, so the solvent does not evaporate from the paper","To stop the amino acids escaping","To keep light out"],0],
 ["A spot moved 3.6 cm. The solvent front moved 9.0 cm. What is the Rf value?",["0.40","2.5","0.36"],0]];
QS.forEach(q=>{const right=q[1][q[2]],o=[...q[1]];for(let i=o.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}q[1]=o;q[2]=o.indexOf(right)});// shuffle answer order each visit
// ---------- state ----------
let st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,done:{},busy:0,meas:null};
const saved=window.claude?.hot?.data;if(saved&&saved.phase)Object.assign(st,saved,{busy:0});
window.claude?.hot?.snapshot?.(()=>({coat:st.coat,gog:st.gog,glo:st.glo,phase:st.phase,a:st.a,b:st.b,done:st.done}));

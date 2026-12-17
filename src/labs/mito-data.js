// ---------- data ----------
const STEPS=[['cut','5 mm root tip cut off','Only the tip is used because the meristem, where cells are dividing, is in the last few millimetres of the root.'],
 ['hcl','Warmed in 1 M HCl at 60 °C','The hot acid hydrolyses the middle lamella that holds the cells together, so they separate when squashed. It also lets the stain get in.'],
 ['stain','Stained with toluidine blue','Toluidine blue stains DNA dark blue, so the chromosomes stand out against the pale cytoplasm.'],
 ['tease','Broken up with a mounted needle','Teasing the tip apart helps the cells spread out into a thin layer.'],
 ['cover','Coverslip lowered','The coverslip keeps the tissue flat and stops it drying out.'],
 ['squash','Squashed straight down through filter paper','Pressing straight down without twisting spreads the cells into a single layer, without smearing the chromosomes. The filter paper soaks up extra stain.'],
 ['stage','Slide on the microscope stage','Find the cells at low power first, then move up to high power to see the chromosomes.'],
 ['count','Cells counted','Count at least 20 cells, sorting each into interphase (smooth round nucleus) or dividing (chromosomes visible).'],
 ['mi','Mitotic index worked out','Mitotic index = number of cells in mitosis ÷ total number of cells counted. It shows what fraction of cells are dividing.'],
 ['pro','Prophase found','Prophase: chromosomes condense and become visible as long threads. The nuclear envelope breaks down.'],
 ['meta','Metaphase found','Metaphase: chromosomes line up on the equator of the spindle.'],
 ['ana','Anaphase found','Anaphase: sister chromatids are pulled apart to opposite poles. They look like V shapes, centromere first.'],
 ['telo','Telophase found','Telophase: two groups of chromosomes reach the poles and new nuclear envelopes form. A cell plate starts to divide the cell.']];
// stage cells in the reference photo (1000 px image of 1122 px original, 0.891 scale)
const SC=1000/1122,STG={pro:[276,443,95],meta:[616,270,58],ana:[489,949,95],telo:[293,877,100],inter:[932,172,70]};
const STAGE_ORDER=['pro','meta','ana','telo'],STAGE_NAME={pro:'prophase',meta:'metaphase',ana:'anaphase',telo:'telophase',inter:'interphase'};
const QS=[["Why is the root tip put in warm hydrochloric acid?",["To hydrolyse the middle lamella so the cells separate, and to let the stain in","To kill bacteria on the root","To make the chromosomes divide faster"],0],
 ["Why is only the last 5 mm of the root used?",["The meristem, where cells divide by mitosis, is at the root tip","It is the easiest part to cut","The stain only works on the tip"],0],
 ["Why should you press straight down on the coverslip and not twist it?",["To spread the cells into a single layer without breaking or smearing them","To stop the coverslip sticking","To push the stain out of the cells"],0],
 ["In a field of view, 4 cells are in mitosis out of 80 cells counted. What is the mitotic index?",["0.05","0.20","20"],0],
 ["In which stage are the chromosomes lined up on the equator of the spindle?",["Metaphase","Anaphase","Prophase"],0]];
QS.forEach(q=>{const right=q[1][q[2]],o=[...q[1]];for(let i=o.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}q[1]=o;q[2]=o.indexOf(right)});// shuffle answer order each visit
// ---------- state ----------
let st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,s:0,done:{},busy:0};
const saved=window.claude?.hot?.data;if(saved&&saved.phase)Object.assign(st,saved,{busy:0});
window.claude?.hot?.snapshot?.(()=>({coat:st.coat,gog:st.gog,glo:st.glo,phase:st.phase,a:st.a,b:st.b,s:st.s,done:st.done}));

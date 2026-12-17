# 3D Practical Labs (in development)

Not linked from the site yet. Pages carry `noindex`.

- Live at https://thesciencerealms.github.io/quiztoplasm/labs/ and linked from the Quiztoplasm home page.
- `food/` Practical 1, Biochemical tests (CCEA 1.1.8), playable.
- `micro/` Practical 5, Microscopy (CCEA 1.4.7), playable.
- `osmo/` Practical 6, Water potential: potato and onion (CCEA 1.5.4), playable. Red onion photos: Gabe Classon (Wikimedia Commons, CC0).
- `mito/` Practical 7, Mitosis: root tip squash (CCEA 1.6.8), playable. Squash photo by Adrianna Kelly; prepared slide "Onion root mitosis" by staticd (Wikimedia Commons, CC BY-SA 3.0). Onion by ScanWOW.com (Sketchfab, CC BY 4.0) with roots from Open 3D Models (CC BY 4.0), baked into `s-onion-roots.json` by `src/labs/bake-onion-roots.html`.
- `heart/` Practical 10, Heart dissection (CCEA 2.1.19), playable.
- Lab Studio (layout editor, unlisted): `labs-dev/studio/`.
- `models/` 3D models as glTF JSON with embedded data (one copy, shared by both pages).
- `vendor/` three.js r160 and the add-ons the pages use.
- `MODEL-LIST.md` the approved model list for all AS Biology practicals.

Open locally with any static server (for example `python3 -m http.server`) from this folder's parent, then visit `/labs-dev/food/`.

## Model credits

- vinish.dev (CC BY 4.0): lab bench, fume hood, fridge, microscope, Bunsen burner, beaker set, test tube rack, retort stand, eye wash station, anatomical heart, full skeleton, DNA double helix, glucose molecule.
- mint.gg (CC0): nitrile glove, goggles, water bath, dropper bottle, wash bottle, lab coat, scalpel, forceps, scissors, hand lens, digital balance, centrifuge, centrifuge tube, mortar and pestle, thermometer, syringe, stopwatch, spatula, pipette, measuring cylinder, heart cross-section, ileum villi block, intestines, salt crystal lattice.
- Sketchfab (CC BY 4.0): amber dropper bottle (1catalogue), scalpel (Judith Solomon), awl recoloured as a mounted needle (mnardia1996mor), plastic tray (Aullwen), metal tray (silvershieldassets), cutting board (marcosramone25), dissected cow heart (robstoll), sheep heart (mtaesiri), beaker (itschemistry2), U-tube (pun1shr), potato (Blender3D), purple onion (mjkzz), beetroot (bsmercantile5), daisy (anezka), jar (rhcreations), sweep net (Yanez-Designs, recoloured).

## Building
Lab sources and scripts are in `src/labs/`: `lab-food-source.html` (Practical 1, edited directly), `build-heart.py` and `build-micro.py` (generate Practicals 10 and 5 from the food lab), `mk-needle.py`, `glb2json.py`, and Playwright play-through tests in `tests/`. The scripts were written for a scratch folder, so their paths need pointing at a working copy. `golive.py` turns a built page into the live version here (model paths, visit counter, back link, credit line).
- Room fillers (Studio, CC BY 4.0 on Sketchfab unless noted): lab base cabinet by tboiston, mobile whiteboard by EwanLejkowski, wall whiteboard by Reflex_Entertainment, glass-fronted cabinet by nakedsingularity, lab stool by conndavis20, wall cupboard by ChelseaM; flammables cabinet by vinish.dev (CC BY 4.0). Chromatography: drying oven from mint.gg (CC0), mist spray bottle by maqfab, pencil by FallenBranches (Sketchfab, CC BY 4.0).
- More room fillers: biosafety cabinet from mint.gg (CC0); lab safety poster by jazz-the-giraffe, fire extinguisher by loichuet1, first aid kit by Doctor_Fastoss87, island bench ("Bench Table Kit") by its_amdk (Sketchfab, CC BY 4.0); hot plate stirrer and analytical balance by vinish.dev (CC BY 4.0).
- Chromatography lab oven: "Laboratory drying oven" by GokouFG (Sketchfab, CC BY 4.0), doors animated in code; calculator by niilo.poutanen (Sketchfab, CC BY 4.0).
- `chrom/` Practical 2, Paper chromatography of amino acids (CCEA 1.1.9), playable. Walks between bench, fume cupboard and drying oven. Room layout from the Studio (src/labs/layouts/chrom-final.json).
- Enzymes kit (Studio): spectrophotometer used as the colorimeter, plastic syringe, pipette and dropper bottle from mint.gg (CC0).

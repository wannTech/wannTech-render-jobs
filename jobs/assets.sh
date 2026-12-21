#!/bin/bash
# unduh aset CC0 (Quaternius dll.) dari OpenGameArt, simpan di $WWW/assets, daftar isi di list.txt
A=$WWW/assets; mkdir -p $A; cd $A
UA="Mozilla/5.0"
for pg in stylized-nature-megakit universal-base-characters universal-animation-library ultimate-animated-character-pack lowpoly-rpg-characters ultimate-modular-men-pack ultimate-modular-women-pack stylized-nature-pack textured-lowpoly-trees ultimate-house-interior-pack; do
  curl -sfL -A "$UA" https://opengameart.org/content/$pg -o page_$pg.html || continue
  grep -o 'https://opengameart.org/sites/default/files/[^"]*\.zip' page_$pg.html | sort -u | while read u; do
    f=$(basename "$u"); echo "$pg $u" >> found.txt
    [ -f "$f" ] || curl -sfL -A "$UA" "$u" -o "$f"
  done
done
curl -sfL -A "$UA" "https://opengameart.org/art-search-advanced?keys=quaternius&field_art_type_tid%5B%5D=10&sort_by=created" -o search.html
grep -o 'href="/content/[^"]*"' search.html | sort -u > search_links.txt
for z in *.zip; do echo "== $z $(du -h "$z" | cut -f1)"; unzip -l "$z" | awk '{print $4}' | grep -i '\.\(glb\|gltf\|blend\|fbx\)$' | head -400; done > list.txt
ls -la > ls.txt

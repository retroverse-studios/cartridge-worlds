#!/bin/zsh
# usage: gen.sh  (reads prompts.tsv: name<TAB>size<TAB>seed<TAB>prompt)
STYLE="1981 vintage video game box art, epic airbrushed painting, rich saturated gouache and airbrush, 1980s pulp adventure illustration, no text"
NEG="text, letters, numbers, words, typography, logo, watermark, signature, frame, border, photo, 3d render, anime, cartoon, blurry"
while IFS=$'\t' read -r name size seed prompt; do
  [[ -z "$name" || "$name" == \#* ]] && continue
  [[ -f "$name.png" ]] && continue
  limn -m juggernautXL_v9 -s "$size" --seed "$seed" --negative "$NEG" -o "$name.png" "$STYLE, $prompt" >/dev/null 2>&1 && echo "ok $name" || echo "FAIL $name"
done < prompts.tsv

#!/bin/bash
# unduh pack gratis dari itch.io (nama-harga-bebas, tanpa bayar): universal-base-characters
A=$WWW/assets; mkdir -p $A; cd $A; UA="Mozilla/5.0"; CJ=/tmp/itch.cookies
for G in universal-base-characters; do
  P=https://quaternius.itch.io/$G
  curl -s -A "$UA" -c $CJ -b $CJ $P -o itch_$G.html
  TOK=$(grep -o 'name="csrf_token" value="[^"]*"' itch_$G.html | head -1 | sed 's/.*value="//;s/"$//')
  echo "tok=${TOK:0:8}" > itch_$G.log
  J=$(curl -s -A "$UA" -c $CJ -b $CJ -X POST --data-urlencode "csrf_token=$TOK" $P/download_url); echo "$J" >> itch_$G.log
  DL=$(echo "$J" | python3 -c 'import sys,json; print(json.load(sys.stdin)["url"])')
  KEY=${DL##*/}
  curl -s -A "$UA" -c $CJ -b $CJ "$DL" -o itchdl_$G.html
  TOK2=$(grep -o 'name="csrf_token" value="[^"]*"' itchdl_$G.html | head -1 | sed 's/.*value="//;s/"$//'); [ -n "$TOK2" ] && TOK=$TOK2
  grep -o 'data-upload_id="[0-9]*"' itchdl_$G.html | sort -u | grep -o '[0-9]*' > ids_$G.txt
  grep -o 'class="name" title="[^"]*"' itchdl_$G.html >> itch_$G.log
  while read ID; do
    KD=$(python3 -c 'import sys,urllib.parse; print(urllib.parse.unquote(sys.argv[1]))' "$KEY")
    for V in 4 5 1 2 3; do
      case $V in
        4) J2=$(curl -s -A "$UA" -c $CJ -b $CJ -H "Referer: $DL" -H "X-Requested-With: XMLHttpRequest" --data-urlencode "csrf_token=$TOK" "$P/file/$ID?source=game_download") ;;
        5) J2=$(curl -s -A "$UA" -c $CJ -b $CJ -H "Referer: $DL" -H "X-Requested-With: XMLHttpRequest" --data-urlencode "csrf_token=$TOK" "$P/file/$ID?source=game_download&after_download_lightbox=true&as_props=1") ;;
        1) J2=$(curl -s -A "$UA" -c $CJ -b $CJ -X POST --data-urlencode "csrf_token=$TOK" -G --data-urlencode "key=$KD" --data-urlencode "source=game_download" "$P/file/$ID") ;;
        2) J2=$(curl -s -A "$UA" -c $CJ -b $CJ --data-urlencode "csrf_token=$TOK" --data-urlencode "key=$KD" "$P/file/$ID?source=game_download") ;;
        3) J2=$(curl -s -A "$UA" -c $CJ -b $CJ -H "Referer: $DL" -H "X-Requested-With: XMLHttpRequest" --data-urlencode "csrf_token=$TOK" "$P/file/$ID?source=game_download&key=$KEY&after_download_lightbox=true") ;;
      esac
      echo "$ID v$V $J2" >> itch_$G.log
      U=$(echo "$J2" | python3 -c 'import sys,json; print(json.load(sys.stdin).get("url",""))' 2>/dev/null)
      if [ -n "$U" ]; then curl -sL -A "$UA" "$U" -o ${G}_$ID.zip; break; fi
    done
  done < ids_$G.txt
done
for z in universal-base-characters_*.zip; do echo "== $z $(du -h "$z" | cut -f1)"; unzip -l "$z" | awk '{print $4}' | head -200; done > list_ubc.txt

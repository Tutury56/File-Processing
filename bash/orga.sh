#!/bin/env bash

ser=0
count=0
tmp=0
for folder in *\(??*\); do
	for serie in "$folder"/*; do
		ecrire=""
		ser=$(($ser + 1))
		count=0
		tmp=0
		for chap in "$serie"/*; do
			case "$chap" in
				*.cbz)	somme=0
					for n in $(echo "$chap" | grep -oE '[0-9]+'); do
						somme=$((somme + n))
					done
					ecrire+="$somme "

					count=$(($count + 1))
					;;
				*_tmp)  tmp=$(($tmp + 1))
					;;
				*) echo ---"$chap"
					;;
			esac
		done

		if [ $tmp -ne 0 ]; then
			echo $serie
			echo \|-number of chapter : $count
			echo $ecrire
			echo \|-number of temp : $tmp
		fi
	done
done

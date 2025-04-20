#!/bin/bash
export AA=$(date +%Y)
export MM=$(date +%m)
export DD=$(date +%d)
export AAprec=$(date -d "yesterday" +%Y)
export MMprec=$(date -d "yesterday" +%m)
export DDprec=$(date -d "yesterday" +%d)
export AAnext=$(date -d "tomorrow" +%Y)
export MMnext=$(date -d "tomorrow" +%m)
export DDnext=$(date -d "tomorrow" +%d)
export PWD=$(pwd)

cd ..
mkdir -p input/${AA}${MM}${DD}
mkdir -p data/${AA}${MM}${DD}
mkdir -p output/${AA}${MM}${DD}
cd scr 
# Process current day data (00h to 24h)
for i in $(seq -f "%02g" 0 1 24); do
        if [ ! -f ${PWD}/../input/${AA}${MM}${DD}/tmax_${AA}${MM}${DD} ]; then
                ./edf ${PWD}/../namel/namel_tmax /fennecData/data/chprod/AROME/FULLPOS/${AA}/${MM}/${DD}/r00/FULLPOS_${AA}${MM}${DD}00_00${i}
                mv ASCII.FULLPOS_${AA}${MM}${DD}00_00${i} ${PWD}/../data/${AA}${MM}${DD}/tmax_${AA}${MM}${DD}_${i}
                rm INFO.FULLPOS_${AA}${MM}${DD}00_00${i}
        fi
done

# Process accumulated precipitation for previous day
if [ ! -f ${PWD}/../input/${AA}${MM}${DD}/acpluie_${AAprec}${MMprec}${DDprec} ]; then
        ./edf ${PWD}/../namel/namel_acpluie /fennecData/data/chprod/AROME/FULLPOS/${AAprec}/${MMprec}/${DDprec}/r00/FULLPOS_${AAprec}${MMprec}${DDprec}00_0024
        mv ASCII.FULLPOS_${AAprec}${MMprec}${DDprec}00_0024 ${PWD}/../input/${AA}${MM}${DD}/acpluie_${AAprec}${MMprec}${DDprec}
        rm INFO.FULLPOS_${AAprec}${MMprec}${DDprec}00_0024
fi

# Process next day data (from 24h to 48h but renamed 00h to 24h)
for i in $(seq -f "%02g" 0 1 24); do
        j=$(printf "%02d" $((10#$i + 24))) # Shift hours from 24h-48h to 00h-24h
        if [ ! -f ${PWD}/../input/${AA}${MM}${DD}/tmax_${AAnext}${MMnext}${DDnext} ]; then
                ./edf ${PWD}/../namel/namel_tmax /fennecData/data/chprod/AROME/FULLPOS/${AA}/${MM}/${DD}/r00/FULLPOS_${AA}${MM}${DD}00_00${j}
                mv ASCII.FULLPOS_${AA}${MM}${DD}00_00${j} ${PWD}/../data/${AA}${MM}${DD}/tmax_${AAnext}${MMnext}${DDnext}_${i}
                rm INFO.FULLPOS_${AA}${MM}${DD}00_00${j}
        fi
done
# Process accumulated precipitation for today
if [ ! -f ${PWD}/../input/${AA}${MM}${DD}/acpluie_${AA}${MM}${DD} ]; then
        ./edf ${PWD}/../namel/namel_acpluie /fennecData/data/chprod/AROME/FULLPOS/${AA}/${MM}/${DD}/r00/FULLPOS_${AA}${MM}${DD}00_0024
        mv ASCII.FULLPOS_${AA}${MM}${DD}00_0024 ${PWD}/../input/${AA}${MM}${DD}/acpluie_${AA}${MM}${DD}
        rm INFO.FULLPOS_${AA}${MM}${DD}00_0024
fi
# Exécution des scripts Python pour analyse
python3 tmax.py
python3 kbdi.py
python3 kbdi_nextday.py




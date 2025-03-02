#!/bin/bash     
DATE=`cat $PWD/date`
AA=`echo $DATE |cut -c1-4`
MM=`echo $DATE |cut -c5-6`
DD=`echo $DATE |cut -c7-8`
RES=`echo $DATE |cut -c9-10`


dir=`pwd`
bin=${dir}/bin/edf
namel_dir=${dir}/templates/edf
fp_dir=${dir}/fp/${AA}${MM}${DD}
fp_name=FULLPOS_${AA}${MM}${DD}${RES}_00
out_ascii=${dir}/output/${AA}${MM}${DD}

mkdir -p ${out_ascii}


for par in clst clsu clsv clsh 
    do
    for echeance in {00..24..03}
        do
        ${bin} ${namel_dir}/namel_${par} ${fp_dir}/${fp_name}${echeance}
        mv ASCII.${fp_name}${echeance}  ${out_ascii}/${par}_${echeance}
        rm INFO* 
        done
    done 





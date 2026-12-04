# -*- coding: utf-8 -*-
"""
Created on Thu Mar 20 17:53:40 2025

@author: onewi
"""

file = open("20250320_strain_seq_consensusV2.fasta","r", encoding="utf-16")

clean_file= open("20250320_strain_seq_consensusV2_cleaned.fasta","w")

for line in file:
    if ">"  in line:
        clean_file.write(line)
    else:
        for seqment in range(0,len(line),60):
            new_line=line[seqment:seqment+60]+"\n"
            clean_file.write(new_line)
            
file.close()
clean_file.close()

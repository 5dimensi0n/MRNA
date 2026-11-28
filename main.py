from termcolor import colored
from tqdm import tqdm
import time
codons = {
    "TTT": "Phenylalanine ", "TCT": "Serine ", "TAT": "Tyrosine ", "TGT": "Cysteine ", 
    "TTC": "Phenylalanine ", "TCC": "Serine ", "TAC": "Tyrosine ", "TGC": "Cysteine ",
    "TTA": "Leucine ", "TCA ": "Serine ", "TAA": "STOP ", "TGA": "STOP ", 
    "TTG": "Leucine ", "TCG ": "Serine ", "TAG": "STOP ", "TGG": "Tryrophan ", 
    
    "CTT" : "Leucine ", "CCT" : "Proline ", "CAT" : "Histidine ", "CGT" : "Arginine ",
    "CTC" : "Leucine ", "CCC" : "Proline ", "CAC" : "Histidine ", "CGC" : "Arginine ",
    "CTA" : "Leucine ", "CCA" : "Proline ", "CAA" : "Glutamine ", "CGA" : "Arginine ",
    "CTG" : "Leucine ", "CCG" : "Proline ", "CAG" : "Glutamine ", "CGG" : "Arginine ",
    
    "ATT" : "Isoleucine ", "ACT" : "Threonine ", "AAT" : "Asparagine ", "AGT" : "Serine ", 
    "ATC" : "Isoleucine ", "ACC" : "Threonine ", "AAC" : "Asparagine ", "AGC" : "Serine ", 
    "ATA" : "Isoleucine ", "ACA" : "Threonine ", "AAA" : "Lysine ", "AGA" : "Arginine ", 
    "ATG" : "Methionine(Start) ", "ACG" : "Threonine ", "AAG" : "Lysine ", "AGG" : "Arginine ", 

    "GTT": "Valine ", "GCT": "Alanine ", "GAT": "Aspartic-acid ", "GGT": "Glycine ", 
    "GTC": "Valine ", "GCC": "Alanine ", "GAC": "Aspartic-acid ", "GGC": "Glycine ",
    "GTA": "Valine ", "GCA": "Alanine ", "GAA": "Glutamic-acid ", "GGA": "Glycine ",
    "GTG": "Valine ", "GCG": "Alanine ", "GAG": "Glutamic-acid ", "GGG": "Glycine ",
}
def decode_dna(dna_sequence, chunk_size=3):
    protein = []
    
    for i in range(0, len(dna_sequence) - chunk_size + 1, chunk_size):
        codon = dna_sequence[i:i+chunk_size]
    
        amino_acid = codons.get(codon, "???")
        protein.append(amino_acid)
        
    return "".join(protein)
def running():
    DNA = input(colored('Insert sequence: ', 'green'))
    def is_valid_dna(s):
        return set(s.upper()).issubset({'G', 'C', 'A', 'T'}) and DNA.startswith("ATG") and DNA.endswith("TGA") or  DNA.endswith("TAA") or  DNA.endswith("TAG")
    if (is_valid_dna(DNA)) == True:
        for i in tqdm(range(100)):
                        time.sleep(0.05)
        MRNA = DNA.translate(str.maketrans({'C': 'G', 'T': 'A', 'A': 'U', 'G': 'C'}))
        print(f"MRNA: {MRNA}")
        ProteinRead = input(colored('Would you like to decode (Y/n): ', 'green'))
        if ProteinRead == "Y" or "y" or "Yes" or "yes":
            for i in tqdm(range(100)):
                time.sleep(0.05)
            result = decode_dna(DNA)
            print(colored(result, 'blue')) 
    else:
        print(colored("invalid sequence, Try to only use the letters GCAT or start with ATG and end with a valid end sequence!", "red"))
        running()
running()

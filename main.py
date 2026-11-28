from termcolor import colored
codons = {
    "TTT": "Phe", "TCT": "Ser", "TAT": "Tyr", "TGT": "Cys", 
    "TTC": "Phe", "TCC": "Ser", "TAC": "Tyr", "TGC": "Cys",
    "TTA": "Leu", "TCA": "Ser", "TAA": " STOP", "TGA": " STOP", 
    "TTG": "Leu", "TCG": "Ser", "TAG": " STOP", "TGG": "TRP", 
    
    "CTT" : "Leu", "CCT" : "Pro", "CAT" : "His", "CGT" : "Arg",
    "CTC" : "Leu", "CCC" : "Pro", "CAC" : "His", "CGC" : "Arg",
    "CTA" : "Leu", "CCA" : "Pro", "CAA" : "Gin", "CGA" : "Arg",
    "CTG" : "Leu", "CCG" : "Pro", "CAG" : "Gin", "CGG" : "Arg",
    
    "ATT" : "Ile", "ACT" : "Thr", "AAT" : "Asn", "AGT" : "Ser", 
    "ATC" : "Ile", "ACC" : "Thr", "AAC" : "Asn", "AGC" : "Ser", 
    "ATA" : "Ile", "ACA" : "Thr", "AAA" : "Lys", "AGA" : "Arg", 
    "ATG" : "Met", "ACG" : "Thr", "AAG" : "Lys", "AGG" : "Arg", 

    "GTT": "Val", "GCT": "Ala", "GAT": "Asp", "GGT": "Gly", 
    "GTC": "Val", "GCC": "Ala", "GAC": "Asp", "GGC": "Gly",
    "GTA": "Val", "GCA": "Ala", "GAA": "Glu", "GGA": "Gly",
    "GTG": "Val", "GCG": "Ala", "GAG": "Glu", "GGG": "Gly",
}
def decode_dna(dna_sequence, chunk_size=3):
    protein = []
    
    for i in range(0, len(dna_sequence) - chunk_size + 1, chunk_size):
        codon = dna_sequence[i:i+chunk_size]
    
        amino_acid = codons.get(codon, "?")
        protein.append(amino_acid)
        
    return "".join(protein)

DNA = input(colored('Insert sequence: ', 'green'))
def is_valid_dna(s):
    return set(s.upper()).issubset({'G', 'C', 'A', 'T'})
if (is_valid_dna(DNA)) == True:
    MRNA = DNA.translate(str.maketrans({'C': 'G', 'T': 'A', 'A': 'U', 'G': 'C'}))
    print(f"MRNA: {MRNA}")
    ProteinRead = input(colored('Would you like to decode (Y/n):', 'green'))
    if ProteinRead == "Y" or "y" or "Yes" or "yes":
        result = decode_dna(DNA)
        print(result) 
else:
    print("invalid sequence, does not contain GCAT")
 

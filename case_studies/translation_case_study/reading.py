inputfile= "DNA.txt"
f=open(inputfile,"r")
seq=f.read().replace("\n","")
seq=seq.replace("\r","")

table={
    'ATA':'I', 'ATC':'I', 'ATT':'I', 'ATG':'M', 
    'ACA':'T', 'ACC':'T', 'ACG':'T', 'ACT':'T',
    'AAC':'N', 'AAT':'N', 'AAA':'K', 'AAG':'K',
    'AGC':'S', 'AGT':'S', 'AGA':'R', 'AGG':'R',
    'CTA':'L', 'CTC':'L', 'CTG':'L', 'CTT':'L',
    'CCA':'P', 'CCC':'P', 'CCG':'P', 'CCT':'P',
    'CAC':'H', 'CAT':'H', 'CAA':'Q', 'CAG':'Q',
    'CGA':'R', 'CGC':'R', 'CGG':'R', 'CGT':'R',
    'GTA':'V', 'GTC':'V', 'GTG':'V', 'GTT':'V',
    'GCA':'A', 'GCC':'A', 'GCG':'A', 'GCT':'A',
    'GAC':'D', 'GAT':'D', 'GAA':'E', 'GAG':'E',
    'GGA':'G', 'GGC':'G', 'GGG':'G', 'GGT':'G',
    'TCA':'S', 'TCC':'S', 'TCG':'S', 'TCT':'S',
    'TTC':'F', 'TTT':'F', 'TTA':'L', 'TTG':'L',
    'TAC':'Y', 'TAT':'Y', 'TAA':'_', 'TAG':'_',
    'TGC':'C', 'TGT':'C', 'TGA':'_', 'TGG':'W'
}

def translate(seq):
    """Translates a string containing a nucleotide sequence into a string
    containing the corresponding sequence of amino acids. Nucleotides are
    translated in triplets uisng the table dictionary; each amino acid
    is encoded with a stringof length 1."""
    protein=""
    #check if len of seq is divisible by 3
    if len(seq) % 3 ==0:
        #loop over in 3s
        for i in range(0,len(seq),3):
            #create the codon
            codon = seq[i:i+3]
            #look up the codon and save to protein string
            protein += table[codon]
    return protein

print(translate("ATAAAA"))

infile="SEQ2.txt"
#creatign a function that reads the file and automatically replaces \n and\r with nothing
def read_seq(inputfile):
    """Reads and returns the input sequence with special characters removed."""
    with open(inputfile,"r") as fi:
        SEQ=fi.read()
    SEQ=SEQ.replace("\n","")
    SEQ=SEQ.replace("\r","")
    return SEQ
prt = read_seq("protein.txt")
dna = read_seq("DNA.txt")
translate(prt)

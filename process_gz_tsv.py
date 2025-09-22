import gzip

# Archivo de entrada y salida
filename = 'levadura.gz'
output_file = filename.split('.')[0] + '_mod.tsv'

with gzip.open(filename, 'rt') as infile, open(output_file, 'w') as outfile:
    for line in infile:
        columns = line.strip().split("\t")  # strip() quita saltos de línea
        if len(columns) >= 4:  # aseguramos que tenga al menos 4 columnas
            codigo = columns[0]
            nombre = columns[3]
            outfile.write(f"{codigo}\t{nombre}\n")

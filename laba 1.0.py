from docx import Document
from fuzzywuzzy import fuzz
from fuzzywuzzy import process
import logging
from datetime import datetime
logging.basicConfig(level=logging.INFO, filename="my_log.logg",filemode="w",  format="%(asctime)s %(levelname)s %(message)s")
time_1 = datetime.now().strftime("%H:%M:%S:%f")
print("Начало levenstein",time_1)

str_1 = "ritten"
str_2 = "written"
def levenstein(str_1, str_2):
    logging.info(f"The start of the cycle")
    n, m = len(str_1), len(str_2)
    if n > m:
        str_1, str_2 = str_2, str_1
        n, m = m, n

    current_row = range(n + 1)
    for i in range(1, m + 1):
        previous_row, current_row = current_row, [i] + [0] * n
        for j in range(1, n + 1):
            add, delete, change = previous_row[j] + 1, current_row[j - 1] + 1, previous_row[j - 1]
            if str_1[j - 1] != str_2[i - 1]:
                change += 1
            current_row[j] = min(add, delete, change)

    return current_row[n]
print(levenstein(str_1, str_2))


def extract_text_from_docx(file_path):
    doc = Document(file_path)
    full_text = []
    for paragraph in doc.paragraphs:
        full_text.append(paragraph.text)
    return '\n'.join(full_text)

logging.info(f"The end of the cycle")
time_1= datetime.now().strftime("%H:%M:%S:%f")

text1 = extract_text_from_docx('text1.docx')
text2 = extract_text_from_docx('text2.docx')
print(text1)
print(text2)

time_2 = datetime.now().strftime("%H:%M:%S:%f")
print("Начало fuzzywuzzy",time_2)
logging.info(f"The start_2 of the cycle")

a = fuzz.ratio(text1, text2)
print(a)

logging.info(f"The end of the cycle")
time_2= datetime.now().strftime("%H:%M:%S:%f")

f = fuzz.partial_ratio(text1, text2)
print(f)
g = fuzz.token_sort_ratio(text1, text2)
print(g)
l = fuzz.token_set_ratio(text1, text2)
print(l)
r = fuzz.WRatio(text1, text2)
print(r)

time_3 = datetime.now().strftime("%H:%M:%S:%f")
print("Начало distance",time_3)
logging.info(f"The start_3 of the cycle")

from Levenshtein import distance
distance(text1, text2)

logging.info(f"The end of the cycle")
time_3= datetime.now().strftime("%H:%M:%S:%f")

print(distance(text1, text2))


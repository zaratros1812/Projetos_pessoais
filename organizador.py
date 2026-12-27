import os
import shutil
from pathlib import Path

#escolher pasta de organização
pasta = Path.home() / "Downloads"

if pasta.exists():
    print('existe')
else: exit
print("--"*20)

categoria = [
    "Imagens",
    "Documentos",
    "Instaladores",
    "Compactados",
    "Audio",
    "Videos",
    "Outros"
]

#se não houver item, criar pasta
for categoria in categoria:
    destino = pasta / categoria
    print(destino)
    if destino.exists():
        print('ok',categoria)
    else:
        destino.mkdir(exist_ok=True)

#verificar oque tem dentro da pasta
for item in pasta.iterdir() :
    if item.is_file(): 
#categorizar 
        extensao = item.suffix.lower()

        if extensao in {".jpeg",".png",".jpg"}:
            categoria = "Imagens"
            destino = pasta/categoria/item.name
            if destino.exists():
                print(f'Item já na pasta : {destino}')
            else:
                 shutil.move(str(item),str(destino))
        elif extensao in {".pdf",".docx",".txt"}:
            categoria = "Documentos"
            destino = pasta/categoria/item.name
            if destino.exists():
                print(f'Item já na pasta : {destino}')
            else:
                 shutil.move(str(item),str(destino))
        elif extensao in {".exe",".msi",".msix"}:
            categoria = "Instaladores"
            destino = pasta/categoria/item.name
            if destino.exists():
                print(f'Item já na pasta : {destino}')
            else:
                 shutil.move(str(item),str(destino))
        elif extensao in {".zip",".rar",".7z"}:
            categoria = "Compactados"
            destino = pasta/categoria/item.name
            if destino.exists():
                print(f'Item já na pasta : {destino}')
            else:
                 shutil.move(str(item),str(destino))
        elif extensao in {".mp3",".wav"}:
            categoria = "Audio"
            destino = pasta/categoria/item.name
            if destino.exists():
                print(f'Item já na pasta : {destino}')
            else:
                 shutil.move(str(item),str(destino))
        elif extensao in {".mp4",".mkv",".avi",".mov"}:
            categoria = "Videos"
            destino = pasta/categoria/item.name
            if destino.exists():
                print(f'Item já na pasta : {destino}')
            else:
                 shutil.move(str(item),str(destino))
        else :
            categoria = "Outros"
            destino = pasta/categoria/item.name
            if destino.exists():
                print(f'Item já na pasta : {destino}')
            else:
                 shutil.move(str(item),str(destino))

# verificar oque sobrou 

for item in pasta.iterdir():
    print(item)
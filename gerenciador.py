import psutil

processos = []

for proc in psutil.process_iter([
    'pid','username','name'
    ]):
    try:
        info = {
            'pid':proc.info['pid'],
            'name':proc.info['name'],
           ## "cpu":proc.cpu_percent(),
            'memory':proc.memory_percent()
        }
        processos.append(info)

    except:
        print('fail')

processos.sort(key = lambda p: p['name'])
for p in processos:
    if p['memory']>2:
        print(
            p['pid'],
            p['name'],
            p['memory']
        )

while True:
    pid = int(input('Cole o PID que deseja encerrar'))
    try:
        processo = psutil.Process(pid)
        processo.terminate()
        processo.wait(timeout=3)
        print('Encerrado')
    except ValueError:
        print('PIB invalido')
    except psutil.NoSuchProcess:
        print('não existe ou encerrado')
    except psutil.AccessDenied:
        print('Acesso negado para encerrar este item')
    except psutil.TimeoutExpired:
        print('Passou de 3 segundos de encerrarmento')
    except:
        print('alguma outra falha')

    print('deseja encerrar mais ?')
    continua = input('S/N').lower()
    if continua == "n":
        break
    else:
        print("proximo PID")
    """"
terminar = input('Cole o PIB que quer encerrar')
psutil.Process.terminate(terminar)
"""
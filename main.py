import math

# ввод значений
q_req = int(input('Требуемое количество ядер CPU: '))
q_cpu = int(input('Количество физических ядер в одном сервере: '))
v_req = int(input('Требуемый объем памяти, ГБ: '))
v_ram = int(input('Объем памяти на сервер, ГБ: '))
v_d = int(input('Объем диска, TiB: '))
# ВУ
def qs_cpu(q_req, q_cpu=(q_cpu-(math.ceil(q_cpu//10))), e_cpu=0.9, o_cpu=1):
    return math.ceil(q_req / (q_cpu * o_cpu * e_cpu))  # метод ceil округляет вверх

def qs_ram(v_req, v_ram, e_ram=0.9):
    return math.ceil(v_req / ((v_ram - 16) * e_ram))

# Ceph

q_d = 8
q_osd = 2 # количество OSD на диске определяется типом диска, для NVMe это 2

def q_cpu_f(qs_osd=(q_osd*q_d), q_cores=32, q_mon=2, q_mds=2, q_os=8):
    # q_cores по умолчанию 32, так как для NVMe-диска берется 4 потока, а оптимальное кол-во дисков - 8
    return (qs_osd * q_cores + q_mon + q_mds + q_os)

def v_ram_f(qs_osd=(q_osd*q_d), v_osd=4, v_mon=5, v_mds=2, v_os=4):
    return (qs_osd * v_osd + v_mon + v_mds + v_os)

def n_sry(v_req, v_d, q_d=q_d, rf=3, e=0.7):
    ans = (v_req * rf) / (q_d * v_d * e)
    return math.ceil(ans / 3) * 3

def separation(servers):
    if servers%9 == 0:
        ans = f'{int(servers/9)} кластеров по 9 узлов'
    elif servers%6 == 0:
        ans = f'{int(servers / 6)} кластеров по 6 узлов'
    else:
        if servers%9 == 6:
            ans = f'{int(servers//9)} кластеров по 9 узлов и 1 кластер на 6 узлов'
        elif servers%9 == 3:
            ans = f'{int(servers//9)} кластеров по 9 узлов и 1 кластер на 3 узла'
    return ans


# вывод количества серверов для ВУ, из двух значений берем максимальное
servers = max(qs_cpu(q_req, q_cpu), qs_ram(v_req, v_ram))
print(f'Необходимое количество серверов для вычислительных узлов: {servers}')

# вывод количества серверов и способ разделения для Ceph
servers = n_sry(v_req, v_d)
print(f'Необходимое количество серверов для Ceph: {servers}')
print(separation(servers))

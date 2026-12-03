from statistics import mean

PERIODOS = (-3, -2, -1, 0, 1, 2)


def simular(tendencia_distinta=False, choque_posterior=False):
    "Devuelve filas (sede, amplía horario, período, visitas)."
    filas = []
    shocks_comunes = (0, 2, 1, 5, 4, 6)
    efectos = {0: 3, 1: 5, 2: 7}
    for tratada in (False, True):
        for indice in range(5):
            sede = f"{'A' if tratada else 'B'}{indice}"
            for periodo, shock in zip(PERIODOS, shocks_comunes):
                visitas = 30 + indice + shock
                if tratada:
                    visitas += 10 + efectos.get(periodo, 0)
                    if tendencia_distinta:
                        visitas += 2 * (periodo + 1)
                    if choque_posterior and periodo >= 0:
                        visitas += 4
                filas.append((sede, tratada, periodo, visitas))
    return filas


def estimar(filas):
    "Calcula contrastes por período con referencia en −1."
    sedes = {}
    for sede, tratada, periodo, visitas in filas:
        asignacion, observaciones = sedes.setdefault(sede, (tratada, {}))
        if asignacion != tratada or periodo in observaciones:
            raise ValueError("Hay asignaciones incoherentes o filas repetidas.")
        observaciones[periodo] = visitas

    grupos = {False: [], True: []}
    for tratada, observaciones in sedes.values():
        if set(observaciones) != set(PERIODOS):
            raise ValueError("Cada sede debe tener los seis períodos.")
        grupos[tratada].append(observaciones)
    if not all(grupos.values()):
        raise ValueError("Se requieren sedes tratadas y comparadoras.")

    def cambio(grupo, periodo):
        return mean(sede[periodo] - sede[-1] for sede in grupos[grupo])

    contrastes = {p: cambio(True, p) - cambio(False, p) for p in PERIODOS}
    return contrastes, mean(contrastes[p] for p in PERIODOS if p >= 0)

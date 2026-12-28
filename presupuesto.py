import pandas as pd

# =====================
# REGLA DE DISTRIBUCIÓN
# =====================
def calcular_distribucion(n_asesores, cvs, nombre=None, rol=None):

    cvs = str(cvs).upper()
    nombre = str(nombre).upper() if nombre else ""
           
    # ==================================================
    # ==================================================
    # 🔴 REGLA ESPECIAL FRONTINO
    # ==================================================
    if cvs in ["GIRARDOTA", "FRONTINO","CAUCASIA", "SEGOVIA"]:
        if rol == "LIDER":
            return 0.50
        else:
            return 0.50


 
    # ==================================================
    # PRADO
    # ==================================================

    if cvs == "PRADO":

        # Líder
        if rol == "LIDER":
            return 1153 / 1500

        # Daniel
        elif "DANIEL" in nombre:
            return 289 / 1500 

        # Yuliana
        elif "YULIANA" in nombre:
            return 58 / 1500 

    # ==================================================
    # DABEIBA
    # ==================================================

    if cvs == "DABEIBA":

        # Líder
        if rol == "LIDER":
            return 1960 / 2000

        # Yeilisa Fernanda
        elif "YEILISA" in nombre:
            return 40 / 2000

    # ==================================================
    # EL BAGRE
    # ==================================================

    if cvs == "EL BAGRE":

        # Líder
        if rol == "LIDER":
            return 1231 / 4000

        # Liliana
        elif "LILIANA" in nombre:
            return 1846 / 4000

        # Darly
        elif "DARLY" in nombre:
            return 923 / 4000
    
    # ==================================================
    # LA ESTRELLA
    # ==================================================

    if cvs == "LA ESTRELLA":

        # Líder
        if rol == "LIDER":
            return 935 / 1800

        # Yuliana
        elif "YULIANA" in nombre:
            return 346 / 1800

        # Julieth
        elif "JULIETH" in nombre:
            return 346 / 1800

        # Yessica
        elif "YESSICA" in nombre:
            return 173 / 1800

    # ==================================================
    # METRO EST. SAN ANTONIO
    # ==================================================

    if cvs == "METRO EST. SAN ANTONIO":

        # Líder
        if rol == "LIDER":
            return 215 / 2500

        # ANDREA
        elif "ANDREA" in nombre:
            return 1981 / 2500

        # Daniel
        elif "DANIEL" in nombre:
            return 158 / 2500

        # Yuliana
        elif "YULIANA" in nombre:
            return 59 / 2500
        
        # Luz
        elif "LUZ" in nombre:
            return 96 / 2500
        
    # ==================================================
    # BELLO
    # ==================================================

    if cvs == "BELLO":

        # Líder
        if rol == "LIDER":
            return 808 / 4000

        # Cristian
        elif "CRISTIAN" in nombre:
            return 1500 / 4000

        # Luz
        elif "LUZ" in nombre:
            return 1500 / 4000

        # Julieth
        elif "JULIETH" in nombre:
            return 192 / 4000

    # ==================================================
    # ENVIGADO
    # ==================================================

    if cvs == "ENVIGADO":

        # Líder
        if rol == "LIDER":
            return 1108 / 4800

        # Luz
        elif "LUZ" in nombre:
            return 1846 / 4800

        # Yessica
        elif "YESSICA" in nombre:
            return 1846 / 4800


    # ==================================================
    # 🔴 REGLAS NORMALES
    # ==================================================

    # Si no hay asesores
    if n_asesores == 0:
        return 1.0

    if rol == "LIDER":

        if n_asesores == 1:
            return 0.40
        elif n_asesores == 2:
            return 0.25
        elif n_asesores >= 3:
            return 0.20

    else:

        if n_asesores == 1:
            return 0.60
        elif n_asesores == 2:
            return 0.375
        elif n_asesores >= 3:
            return 0.266

    return 1.0


# =================================================
# META GENERAL + EJECUCIÓN (RESUMEN POR CVS)
# =================================================
def resumen_meta_general_por_cvs(df):
    resultados = []

    for sucursal, grupo in df.groupby("Sucursal"):
        meta_total = grupo["Meta_General"].iloc[0]

        n_asesores = grupo[grupo["Rol"] == "ASESOR"]["Cedula_Vendedor"].nunique()
        pct_lider, pct_asesores = calcular_distribucion(n_asesores, sucursal)


        puntos_lider = grupo[grupo["Rol"] == "LIDER"]["Puntos"].sum()
        puntos_asesores = grupo[grupo["Rol"] == "ASESOR"]["Puntos"].sum()

        resultados.append({
            "Sucursal": sucursal,
            "Estructura": f"1 Líder + {n_asesores} Asesor(es)",

            "Meta CVS": meta_total,

            "Meta Líder": meta_total * pct_lider,
            "Ejecutado Líder": puntos_lider,
            "Cumplimiento Líder %": round(
                (puntos_lider / (meta_total * pct_lider)) * 100, 2
            ) if meta_total * pct_lider > 0 else 0,

            "Meta Asesores": meta_total * pct_asesores,
            "Ejecutado Asesores": puntos_asesores,
            "Cumplimiento Asesores %": round(
                (puntos_asesores / (meta_total * pct_asesores)) * 100, 2
            ) if meta_total * pct_asesores > 0 else 0,
        })

    return pd.DataFrame(resultados)


# =================================================
# KPI POR PRODUCTO + EJECUCIÓN (RESUMEN POR CVS)
# =================================================
def resumen_kpi_producto_por_cvs(df):
    resultados = []

    for (sucursal, producto), grupo in df.groupby(["Sucursal", "Producto"]):
        meta_producto = grupo["Meta_Producto"].iloc[0]

        n_asesores = grupo[grupo["Rol"] == "ASESOR"]["Cedula_Vendedor"].nunique()
        pct_lider, pct_asesores = calcular_distribucion(n_asesores, sucursal)


        puntos_lider = grupo[grupo["Rol"] == "LIDER"]["Puntos"].sum()
        puntos_asesores = grupo[grupo["Rol"] == "ASESOR"]["Puntos"].sum()

        resultados.append({
            "Sucursal": sucursal,
            "Producto": producto,

            "Meta Producto": meta_producto,

            "Meta Líder": meta_producto * pct_lider,
            "Ejecutado Líder": puntos_lider,
            "Cumplimiento Líder %": round(
                (puntos_lider / (meta_producto * pct_lider)) * 100, 2
            ) if meta_producto * pct_lider >= 0 else 0,

            "Meta Asesores": meta_producto * pct_asesores,
            "Ejecutado Asesores": puntos_asesores,
            "Cumplimiento Asesores %": round(
                (puntos_asesores / (meta_producto * pct_asesores)) * 100, 2
            ) if meta_producto * pct_asesores >= 0 else 0,
        })

    return pd.DataFrame(resultados)

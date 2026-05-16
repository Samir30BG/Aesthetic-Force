def calcular_gasto_energetico(usuario, actividad):

    if usuario.genero == "masculino":
        tmb = (10 * usuario.peso) + (6.25 * usuario.altura) - (5 * usuario.edad) + 5
    else:
        tmb = (10 * usuario.peso) + (6.25 * usuario.altura) - (5 * usuario.edad) - 161

    if actividad == 1:
        return tmb * 1.2
    elif actividad == 2:
        return tmb * 1.55
    else:
        return tmb * 1.9


def calcular_plan_nutricional(usuario, actividad):

    gasto = calcular_gasto_energetico(usuario, actividad)

    peso = usuario.peso
    objetivo = usuario.objetivo
    sexo = usuario.genero

    if sexo == "masculino":
        if objetivo == "subir":
            proteinas = 1.7 * peso
            calorias = gasto + 300
            carb = 0.5
            grasa = 0.25

        elif objetivo == "mantener":
            proteinas = 1.4 * peso
            calorias = gasto
            carb = grasa = 0.33

        else:  # bajar
            proteinas = 2.4 * peso
            calorias = gasto - 300
            carb = 0
            grasa = 0.5

    else:
        if objetivo == "subir":
            proteinas = 1.7 * peso
            calorias = gasto + 300
            carb = 0.5
            grasa = 0.25

        elif objetivo == "mantener":
            proteinas = 1.4 * peso
            calorias = gasto
            carb = grasa = 0.33

        else:  # bajar
            proteinas = 2.0 * peso
            calorias = gasto - 300
            carb = 0
            grasa = 0.5

    # Conversión a gramos
    calorias_proteinas = proteinas * 4
    calorias_restantes = calorias - calorias_proteinas

    calorias_carbs = calorias_restantes * carb
    calorias_grasa = calorias_restantes * grasa

    carbohidratos = calorias_carbs / 4
    grasas = calorias_grasa / 9

    return {
        "calorias": round(calorias),
        "proteinas": round(proteinas, 1),
        "carbohidratos": round(carbohidratos, 1),
        "grasas": round(grasas, 1)
    }
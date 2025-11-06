
#POR NADA DEL MUNDO MODIFICAR ESTE ARCHIVO


import random #para realizar selecciones aleatorias, en este caso las cartas de tarot
import time  #para poder hacer las opciones de tiempo como la de esperar 30 segundos antes de preguntar algo
import sys  #es para que se pueda usar el 'flush' de manera correcta, es una función relacionada con 
#la ejecucion de python
import os #es para poder interactuar con el sistema y poder acceder a archivos en la compu

cartas_del_tarot = {
    # Aqui están los Arcanos Mayores(22) con su significado breve en una frase y algunas palabras clave
    "El Loco": "Se avecina una época de nuevos comienzos, siéntete libre de vivirlos!, algunas palabras clave son: aventura, inocencia, libertad, pureza.",
    "El Mago": "Siempre recuerda tu poder personal, haz un buen uso de el!,algunas palabras clave son: creatividad, acción, sabiduría.",
    "La Sacerdotisa": "Recuerda hacerle caso a tu intuición, es una herramienta poderosa!,algunas palabras clave son: misterio, sabiduría oculta, espiritual, subconsciente.",
    "La Emperatriz": "Escucha tu lado de energía femenina y tus emociones, no los dejes de lado!, algunas palabras clave son: abundancia, naturaleza, feminidad, emociones.",
    "El Emperador": "Utiliza la experiencia que haz adquirido del pasado!, algunas palabras clave son: autoridad, estructura, control, estabilidad, logros.",
    "El Hierofante": "No olvides lo que consideras un ritual del día a día!, algunas palabras clave son: tradición, religión, espiritualidad, hacer lo correcto.",
    "Los Enamorados": "El amor siempre está en ti y para ti, tomarás decisiones importantes!, algunas palabras clave son: amor, decisiones, emociones,valores, inicio de relaciones románticas.",
    "El Carro": "Recuerda que todo está en constante movimiento, las cosas se acercan rápidamente a ti!, algunas palabras clave son: victoria, avances rápidos, determinación.",
    "La Fuerza": "Puede simbolizar buena suerte en algo, todo está bajo tu control!, algunas palabras clave: coraje, determinación, autocontrol, pasión",
    "El Ermitaño": "Realiza una introspección, la respuesta siempre ha estado en ti!, algunas palabras clave son: búsqueda interior, soledad, reflexión, guía espiritual.",
    "La Rueda de la Fortuna": "Simplemente déjale las cosas al destino y verás que la suerte está de tu lado!, algunas palabras clave son: cambios repentinos, destino, ciclos, buena suerte.",
    "La Justicia": "Todo sucederá cuando sea el momento justo!, algunas palabras clave son: equilibrio, verdad, justicia, karma, honestidad.",
    "El Colgado": "Quizá sea momento de dejar las cosas quietas y buscar una nueva perspectiva, recuerda que el colgado está ahí porque así lo decidió!, algunas palabras clave son: perspectiva, sacrificio, espera, nuevos puntoa de vista.",
    "La Muerte": "Se acerca el fin de un ciclo y el inicio de otro, no te resistas al cambio ya que es bueno!, algunas palabras clave son: transformación, cambio radical, final e inicio.",
    "La Templanza": "Trabaja en el equilibrio, recuerda 'In Medio Virtus' (en el medio, está la virtud)!, algunas palabras clave son: moderación, paciencia, equilibrio, autocontrol.",
    "El Diablo": "No escapes de tu propia responsabilidad, recuerda que te puedes liberar de las ataduras cuando tu quieras!, algunas palabras clave son: apego, tentación, libre albeldrío.",
    "La Torre": "Recuerda que si una torre está muy alta ya no hay oportunidad de construir hacia arriba, a veces la destruccion es buena!, algunas palabras clave son: caos, ruptura, revelación, cambios.",
    "La Estrella": "Sigue adelante y ten confianza no solo en ti sino también en las fuerzas universales, puede que uno de tus deseos se cumpla muy pronto!, algunas palabras clave son: esperanza, inspiración, serenidad, espiritualidad, deseos.",
    "La Luna": "Recuerda que aún en la oscuridad hay un poco de luz, aprovechala para ver más claramente las cosas!, algunas palabras clave son: ilusión, intuición, inseguridad, intenciones ocultas.",
    "El Sol": "Deja que la calidez de los rayos del sol te abraze, todo está mucho mejor ahora!, algunas palabras clave son: éxito, vitalidad, alegría, emoción, positividad.",
    "El Juicio": "Puede que estés atravesando o hayas superado una prueba, haz las cosas bien y no olvides que cada quien obtiene lo que merece y por lo que trabajó!, algunas palabras clave son: renacimiento, renovación, despertar, pruebas superadas.",
    "El Mundo": "Lograste terminar correctamente un ciclo, mira donde estás ahora!, algunas palabras clave son: realización, integración, éxito, cambios importantes. ",
    # Arcanos Menores (Copas, Espadas, Bastos, Oros) y sus palabras clave
    "As de Copas":  "Nuevos comienzos emocionales, amor, creatividad, sentimientos.",
    "Dos de Copas": "asociación, unión, reconciliación, coincidir.",
    "Tres de Copas": "celebración, amistad, comunidad, felicidad.",
    "Cuatro de Copas": "descontento, reevaluación, introspección, prestar atención a los alrededores.",
    "Cinco de Copas": "pérdida, duelo, arrepentimiento, perseverancia.",
    "Seis de Copas": "nostalgia, recuerdos, infancia, aprecio.",
    "Siete de Copas": "opciones, ilusión, fantasía, cuidado.",
    "Ocho de Copas": "abandono, búsqueda de propósito, retiro, mejoría.",
    "Nueve de Copas": "satisfacción, realización, felicidad, esfuerzo que dió frutos.",
    "Diez de Copas": "Armonía, felicidad familiar, bendiciones",
    "Sota de Copas": "Creatividad, inspiración, mensaje emocional",
    "Caballo de Copas": "Romance, encanto, idealismo",
    "Reina de Copas": "Empatía, compasión, intuición",
    "Rey de Copas": "Control emocional, diplomacia, balance",
    "As de Espadas": "Claridad, verdad, nuevos comienzos",
    "Dos de Espadas": "Decisión difícil, equilibrio, bloqueo",
    "Tres de Espadas": "Dolor, traición, pérdida",
    "Cuatro de Espadas": "Descanso, recuperación, meditación",
    "Cinco de Espadas": "Conflicto, derrota, tensión",
    "Seis de Espadas": "Transición, cambio, recuperación",
    "Siete de Espadas": "Engaño, estrategia, evasión",
    "Ocho de Espadas": "Restricción, atrapamiento, limitación",
    "Nueve de Espadas": "Ansiedad, desesperación, pesadillas",
    "Diez de Espadas": "Final doloroso, traición, colapso",
    "Sota de Espadas": "Curiosidad, vigilancia, nuevas ideas",
    "Caballo de Espadas": "Ambición, acción rápida, defensa",
    "Reina de Espadas": "Independencia, percepción, verdad",
    "Rey de Espadas": "Razonamiento, autoridad, lógica",
    "As de Bastos": "Nuevo comienzo, inspiración, acción",
    "Dos de Bastos": "Planeación, decisiones, progreso",
    "Tres de Bastos": "Expansión, visión, oportunidades",
    "Cuatro de Bastos": "Celebración, hogar, comunidad",
    "Cinco de Bastos": "Conflicto, competencia, desafío",
    "Seis de Bastos": "Victoria, reconocimiento, éxito",
    "Siete de Bastos": "Defensa, perseverancia, coraje",
    "Ocho de Bastos": "Movimiento rápido, progreso, acción",
    "Nueve de Bastos": "Resistencia, coraje, persistencia",
    "Diez de Bastos": "Carga, responsabilidad, agotamiento",
    "Sota de Bastos": "Exploración, entusiasmo, mensaje",
    "Caballo de Bastos": "Energía, aventura, impulso",
    "Reina de Bastos": "Confianza, determinación, pasión",
    "Rey de Bastos": "Liderazgo, visión, honor",
    "As de Oros": "Nueva oportunidad, abundancia, prosperidad",
    "Dos de Oros": "Equilibrio, adaptabilidad, cambio",
    "Tres de Oros": "Trabajo en equipo, colaboración, habilidad",
    "Cuatro de Oros": "Control, seguridad, retención",
    "Cinco de Oros": "Pérdida, dificultad, pobreza",
    "Seis de Oros": "Generosidad, caridad, ayuda",
    "Siete de Oros": "Evaluación, reflexión, resultados",
    "Ocho de Oros": "Diligencia, maestría, práctica",
    "Nueve de Oros": "Independencia, logro, gratitud",
    "Diez de Oros": "Herencia, riqueza, estabilidad familiar",
    "Sota de Oros": "Nuevas oportunidades, estudio, enfoque",
    "Caballo de Oros": "Fiabilidad, trabajo duro, responsabilidad",
    "Reina de Oros": "Practicidad, seguridad, abundancia",
    "Rey de Oros": "Disciplina, éxito, seguridad financiera"
}
'''Esta funcion nos imprime un mensaje que indica que el programa está cargando, "end=''" es para que no de un salto de linea
es decir, que siga imprimiendo en la misma, la parte de "sys.stdout.flush()" es una funcion que "fuerza" a que se imprima el texto
antes de que empiece el ciclo que va a imprimir puntito por puntito, para la parte de "for _ in range(5):" lo que hace es un bucle 
que se va a repetir 5 veces. tiene guion bajo y no letra porque el guion nos indica que la variable del bucle no se va a usar
directamente, "time.sleep(1)" pausa la ejecución del bucle un segundo en cada iteración, asi que se esperan 5 segundos en total
y se va a imprimir un punto en la misma linea cada que eso suceda,es decir cada que pase el ciclo, "flush= True" hace que se impriman
los puntos sin esperar a que se llene el buffer, para dar une fecto animado asi más bonito.'''
def mensajedeespera():
    print('\nEl programa está cargando, porfis espera unos segundos ᓚᘏᗢ', end='')
    sys.stdout.flush()
    for _ in range(5):
        time.sleep(1)
        print('.', end="", flush=True)
    print('\nListo! Gracias por esperar, aquí está el menú ♡: ')

'''Con el input se recibe la fecha, la pido en un formato en específico pero igual con "map(int..)" se "crea una función"
para convertir a enteros, con el "split" se separan con / y nos regresa la fecha ya acomodada, el hecho que este separada
como "dia, mes, año" es para extraer cada parte específica de la fecha que se puso en el input y almacenarla en variables
separadas para poder manipularla más facil.'''
def recibir_fecha():
    inputfecha = input('Escribe aquí la fecha porfis (utiliza el formato dd/mm/yyyy)!: ')
    dia, mes, año = map(int, inputfecha.split('/'))
    return (dia, mes, año)

'''El input es de nuevo, para poner el nombre del archivo, pero para evitar errores lo pedí sin extensión y ya después yo
le concateno la extensión para poder crear el archivo, "with open(archivonombre, 'w') as archivo:"es para abrir el archivo
en modo escritura, si ya hay un archivo llamado asi se escribe en el y si no se crea, "with open" asocia el archivo con la
variable archivo  para que se guarde ahí, tambienhaciendo que se cierre automáticamnete sin la necesidad de usar close(),
las lineas que tienen "Archivo.write" hace que se escriba automaticamente dentro del archivo, en este caso la fecha y 
"Historial de lecturas" con salto de linea, la fecha se escribe con la función que declaré antes,por ultimo se escribe
en la consola que el archvo fue creado con exito.'''
def archivocrear(fecha):
    archivonombre = input('Escribe aquí el nombre del archivo que quieres crear (sin extensión!): ') + '.txt'
    with open(archivonombre, 'w') as archivo:
        archivo.write(f'Fecha: {fecha[0]}/{fecha[1]}/{fecha[2]}\n')
        archivo.write('Historial de Lecturas:\n')
        print(f"El archivo '{archivonombre}' ha sido creado con éxito ✩.")

'''Aqui después de definir la función se llama a otra que ya está creada (pero está mas abajo), esa opcion de que
archivos hay es para ver los archivos disponibles, el input y el with open funcionan similar que con la función 
pasada con la diferencia de que ahora se abre en modo de "adjuntar", con el input de la variable llamada cont donde
se puede almacenar lo que se desea escribir que después se va a agregar al documento con el archivo.write, que ademas
de lo puesto en el input nos va a agregar un salto de linea, si el cotenido se agregó bien se imprime un mensaje de
exito, si no, se lanza la excepcion del bloque try que puse para que en caso de errores el programa no se pare, si no
simplemente continue dando un mensaje de error que es pues la excepción que nos dice que ek archivo no existe.'''
def escribirenarchivo():
    quearchivoshay()  
    nombredelarchivo = input('Escribe aquí el nombre del archivo donde deseas escribir (sin extensión!): ') + '.txt'
    try:
        with open(nombredelarchivo, 'a') as archivo:
            cont = input('Aqui puedes escribir el contenido que deseas agregar al archivo: ')
            archivo.write(cont + "\n")
            print('El contenido ha sido agregado exitosamente ✩.')
    except FileNotFoundError:
        print('\nUps! este archivo no existe ˙◠˙.')

''' Aqui de nuevo después de definir la función se llama a la función para saber los archivos disponibles, funciona similar
a las funciones anteriores solo que en esta se no modifica o agrega nada a los archivos, el input pide el nombre del archivo
sin extensión para evitar errores, la extensión se concatena automaticamente después, aqui se activa un bloque de excepciones
para evitar que el programa se termine si no se encuentra el archivo escrito, en caso que esto suceda solo nos lanza la excepción 
con un mensaje que nos indica que no existe el archivo, en caso que si exista se imprime su contenido en la consola con el
archivo.read que nos sirve para acceder al contenido de este mismo.'''
def leerarchivo():
    quearchivoshay()  
    archivonom = input('Escribe aquí el nombre del archivo que deseas leer (sin extensión!): ') + '.txt'
    try:
        with open(archivonom, 'r') as archivo:
            contenido = archivo.read()
            print(contenido)
    except FileNotFoundError:
        print('\nUps! este archivo no existe ˙◠˙.')

'''Ahora, esta es la función que se estuvo usando antes para saber los archivos disponibles en la función para leer y escribir en
archivos ya existentes, primero simplemente se imprime el titulo para indicar que es lo que aparecerá a continuación, luego aqui
es donde entra el "import os" ya que se requiere acceder al sistema de la compu para poder buscar los archivos, en este caso 
filtrados por los que terminan en ".txt" (para eso es el "endswith"), el "os.listdir()" es para buscar los archivos "iterandolos"
es decir se hace una "list comprehension" que crea una lista llamada archivos que tiene todos los que encontró antes. Luego con un
bucle for se "recorren" los archivos, enumerate sirve para obtener el indice "i" (que en este caso empieza en 1 gracias a "start=1",
es para evitar errores ) y el nombre del archivo, si se encuentra el archivo se imprime, si no se usa el "if not arhivos" que nos
dice que la lista está vacia, si eso pasa se vuelve True y nos imprime un mensaje que dice que no hay archivos.'''
def quearchivoshay():
    print('\n♡ ⊹₊⟡⋆  Archivos Disponibles  ⋆₊⟡⊹ ♡')
    archivos = [u for u in os.listdir() if u.endswith('.txt')]
    for i, archivo in enumerate(archivos, start=1):
        print(f'{i}. {archivo}')
    if not archivos:
        print('\nUps! No hay archivos disponibles ˙◠˙.')

'''El menú  funciona mediante un ciclo while que primero imrpime 'las opciones, si el usuario tarda mas de 30 segundos escogiendo
 se activa una "función2 que es "time.time" que nos cuenta 30 segundos y pasados esos se da la opción de elegir si se quiere continuar
 con el programa o no, (puse el lower para evitar errores) si no elije si te regresa al inicio del programa y se sale de este mismo
 si el usuario no se tarda simplemente se usa un input para que se elija una opción del menú, estas funciona a base de condicionales
 if y elif dependiendo la opción se invocara a la función correspondiente. Si se elige la opción de cambiar de usuario se activa
 un input para poner un nuevo nombre, si se elige la oción de salir del programa se activa un break, tambien hay un else por si el
 usuario pone alguna opción que no existe.'''
def menu():
    while True:
        print('\n♡ ⊹₊⟡⋆ Menú ⋆₊⟡⊹ ♡')
        print('1.- Leer archivo ꩜ ')
        print('2.- Escribir en archivo ꩜ ')
        print('3.- Crear archivo ꩜ ')
        print('4.- Cambiar de usuario ꩜ ')
        print('5.- Realizar lectura de tarot ꩜ ')
        print('6.- Salir ꩜ ')

        iniciotiempo = time.time()
        opcion = input('Selecciona una de las opciones porfis 𓍊𓋼𓍊𓋼𓍊:')

        if time.time() - iniciotiempo > 30:
            continuar = input('¿Deseas continuar con el programa? (si/no): ')
            if continuar.lower() != 'si':
                print('Regresando a la pantalla inicial del programa ᓚᘏᗢ...')
                break

        if opcion == '1':
            leerarchivo()
        elif opcion == '2':
            escribirenarchivo()
        elif opcion == '3':
            fecha = recibir_fecha()
            archivocrear(fecha)
        elif opcion == '4':
            nombre = input('Escribe aquí tu nombre porfis ♡ : ')
            print(f'Bienvenidx nuevamente, {nombre}! ♡ .')
        elif opcion == '5':
            lectura_tarot()
        elif opcion == '6':
            print('Gracias!, saliendo del programa ᓚᘏᗢ...')
            break
        else:
            print('Ups! Esta opción no es válida, intenta nuevamente porfavor. ')

'''Este era mi programa de la fase 1, se recibe una pregunta en el input y se accede al diccionario de cartas con el.keys,
se elijen 5 cartas al azar con el random.sample, con el list se convierte a lista para que se pueda iterar,después se imprimen
las cartas con un ciclo for que las genera de manera aleatoria y la pregunta, también un mensaje de despedida. '''
def lectura_tarot():
    pregunta = input('\nEscribe aquí tu pregunta al tarot, recuerda creer y concentrarte!: ')
    cartas_random = random.sample(list(cartas_del_tarot.keys()), 5)

    print('\nTu pregunta fue: ', pregunta)
    print('\nLas 5 cartas que el universo seleccionó para ti fueron:')
    for i in cartas_random:
        print(f'✩ {i}: {cartas_del_tarot[i]}')

    print('''\nEspero las cartas hayan aclarado tus dudas, respira hondo y no te olvides de agradecer al universo por la respuesta  ˶ᵔ ᵕ ᵔ˶ 
      DISCLAIMER: Podría darse la situacción que sientas que las cartas no corresponden a una respuesta a tu pregunta, 
      pero no te preocupes! (•᷄- •᷅ ;) , posiblemente es porque es algo que debes escuchar independientemente de tu
      pregunta :O así que intenta analizar como el mensaje puede corresponder a tu vida. \nGracias ദ്ദി(｡•̀ ,<)~✩‧₊.''')

'''Por ultimo aquí declare una funcion que se llama principal (main) que nos da la bienvenida y prregunta el nombre, es por eso que
la bienvenida es personalizada, luego se invoca la función de mensaje de espera y siguiente la de menú, para que pueda funcionar
se usa la parte de "if __name__ == "__main__"", que bueno, al tener varias funciones es una "buena practica" ya que permite que
el script del programa sea independiente por asi decirlo, si el atributo de name es igual a main se invoca la función de principal, eso hace
que se ejecute el programa directamente y no se haga un desastre con todas las funciones, si no sirve para poder exportar el programa
como un modulo en otro archivo.'''
def principal():
    nombre = input('Antes que nada, me gustaría saber tu nombre. Escribe tu nombre aquí porfis ♡ : ')
    print(f'\nBienvenidx a la experiencia de El tarot de Mezz, {nombre}! ')
    mensajedeespera()
    
    menu()

if __name__ == "__main__":
    principal()

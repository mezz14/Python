'''Programa para poder leer el tarot de manera virtual, el usuario ingresa una pregunta cualquiera y como respuesta salen 
5 cartas aleatorias con una breve explicación de cada una '''


#para que las 5 cartas puedan ser aleatorias se tiene que importar la funcion de random ;)
import random

#Aqui hice un diccionario con todas las cartas separadas en arcanos mayores (22) y menores (el resto para completar 78
#cartas) y una breve explicación con palabras clave de cada carta para que sea más entendible ;)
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
    # Arcanos Menores (Copas, Espadas, Bastos, Oros) y su significado con una frase corta y sus palabras clave
    "As de Copas": "Observa tus alrededores, el amor está en el aire!, algunas palabras clave son: Nuevos comienzos emocionales, amor, creatividad, sentimientos.",
    "Dos de Copas": "Posiblemente entres en una relación, o simplemente una alianza!, algunas palabras clave son: asociación, unión, reconciliación, coincidir.",
    "Tres de Copas": "Es momento de celebrar y pasarla bien, aprovéchalo!, algunas palabras clave son: celebración, amistad, comunidad, felicidad.",
    "Cuatro de Copas": "Recuerda reevaluar bien tus opciones, podría ser que lo quieres esté mas cerca de ti de lo que crees!, algunas palabras clave son: descontento, reevaluación, introspección, prestar atención a los alrededores.",
    "Cinco de Copas": "No te preocupes, no todo está perdido aunque así lo parezca!, algunas palabras clave son: pérdida, duelo, arrepentimiento, perseverancia.",
    "Seis de Copas": "Abaraza a tu pasado, recuerda  que todo lo que aprendiste viene de ahí!, algunas palabras clave son: nostalgia, recuerdos, infancia, aprecio.",
    "Siete de Copas": "Cuidado a la hora de tomar decisiones, no todo lo que brilla es oro!, algunas palabras clave son: opciones, ilusión, fantasía, cuidado.",
    "Ocho de Copas": "A veces es mejor no continuar por donde vamos y tratar de buscar un nuevo camino!, algunas palabras clave son: abandono, búsqueda de propósito, retiro, mejoría.",
    "Nueve de Copas": "Tienes todo lo que deseas, pero podrías tener más!, algunas palabras clave son: satisfacción, realización, felicidad, esfuerzo que dió frutos.",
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

#Aquí el usuario podrá poner su pregunta, pero primero quise poner un output que introduzca un poco a como funciona el programa
#para que sea mas sencillo de usar y que sea una mejor experiencia 


print('Bienvenido a la experiencia de El tarot de Mezz,'',' '''siéntete con la libertad de despejar tus dudas sobre
      alguna situación personal ٩(- -"ง)∘∘∘. Si nunca te habían realizado una lectura de tarot, no te preocupes! aquí te dejo una 
      breve explicación de como funciona. \n¿Cómo funciona el Tarot? El Tarot funciona a través de la interpretación simbólica de 
      las cartas. Cada carta tiene su propio significado y representa diferentes aspectos de la vida y la psicología humana. 
      Al realizar una lectura de Tarot, se barajan y se colocan las cartas en un patrón específico, conocido como tirada.
      La tirada que se realiza aquí te dará 5 cartas para responder a tu pregunta. \nAntes de comenzar con tu tirada,
      respira profundo y piensa en tu pregunta, a continuación escríbela ദ്ദി（• ˕ •マ.ᐟ''')




pregunta = input('\nEscribe aquí tu pregunta al tarot, recuerda concentrarte y creer (o_O) !: ') 

#En esta línea, se obtienen 5 cartas diferentes cada vez porque para eso es la función de random.sample(), para que
# nos tire las 5 cartas al azar (honestamente tuve que investigar como se hacia, pero al final si le entendí bien y pude hacer el programa ;)) 
cartas_random = random.sample(list(cartas_del_tarot.keys()), 5)  #nota para recordar: .keys() es un método de los diccionarios en Python que devuelve una vista de todas las claves del diccionario. 

#list es para convertirlo en una lista normal y cualquiera para q se pueda usar con el random.sample(), q nos sirve a la vez
#para escoger el numero de ''items'' random

# En esta partecita de código se muestran las 5 cartas random 
print("\nTu pregunta fue:", pregunta) #aquí se muestra la pregunta que el usario puso en el input de arribita
print("Las 5 cartas que el universo seleccionó para ti fueron: ") #esta linea nomás es para que te diga pues q es lo que va a seguir
for i in cartas_random:    #aqui se inicia un ciclo for, solo como nota, la i es una variable temporal que va a ir recorriendo el bucle, es un iterador
    print(f"> {i}: {cartas_del_tarot[i]}") #aquí el f string es para no usar comas y que el texto se ponga literal 
#i es el nombre de la carta que se va  a imprimir que se busca en el diccionario de ''cartas de tarot''

print('''\nEspero las cartas hayan aclarado tus dudas, respira hondo y no te olvides de agradecer al universo por la respuesta  ˶ᵔ ᵕ ᵔ˶ 
      DISCLAIMER: Podría darse la situacción que sientas que las cartas no corresponden a una respuesta a tu pregunta, 
      pero no te preocupes! (•᷄- •᷅ ;) , posiblemente es porque es algo que debes escuchar independientemente de tu
      pregunta :O así que intenta analizar como el mensaje puede corresponder a tu vida. \nGracias ദ്ദി(｡•̀ ,<)~✩‧₊.''')



''

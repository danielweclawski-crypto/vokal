# B2 Grammatik, Themen 16 bis 30 (Kapitel 6 bis 10).
from niveau_hilfen import G, L, A, U, B

GRAMMATIK = [
    G("g16", "Es ist mir passiert: se me olvidó, se me cayó", "Das unabsichtliche se – Missgeschicke ohne Schuld.",
      "Wenn etwas **aus Versehen** passiert, sagt man im Spanischen nicht »Ich habe vergessen«, sondern »es hat sich mir vergessen«:\n\n"
      "**se + me/te/le/nos/les + Verb + Sache**\n\n"
      "- ***Se me olvidaron** las llaves.* – Ich habe die Schlüssel vergessen.\n- ***Se le cayó** el vaso.* – Ihm ist das Glas heruntergefallen.\n"
      "- ***Se nos acabó** la gasolina.* – Uns ist das Benzin ausgegangen.\n- ***Se me ocurrió** una idea.* – Mir ist eine Idee gekommen.\n\n"
      "Das **Verb richtet sich nach der Sache**, nicht nach der Person: *se me olvid**ó** el libro* – *se me olvid**aron** los libros*.\n\n"
      "Typische Verben: *olvidar, caer, romper, perder, acabar, ocurrir, quedar (se me quedó en casa – ich habe es zu Hause liegen lassen), escapar (se me escapó el bus)*.\n\n"
      "Der Unterschied ist fein, aber wichtig: *Rompí el vaso.* (ich habe es kaputt gemacht) – *Se me rompió el vaso.* (es ist mir kaputtgegangen, nicht meine Absicht).",
      [("Se me olvidó tu cumpleaños. ¡Lo siento!", "Ich habe deinen Geburtstag vergessen. Tut mir leid!"), ("Se le perdieron los lentes.", "Ihm ist die Brille abhandengekommen."),
       ("Se nos acabó el agua.", "Uns ist das Wasser ausgegangen."), ("¿Se te ocurre algo?", "Fällt dir etwas ein?")],
      [L("___ me olvidó el pasaporte.", "Se", "se + me + Verb.", de="Ich habe den Pass vergessen."),
       L("Se me ___ (caer) las llaves.", "cayeron", "Verb nach der Sache (Mehrzahl).", de="Mir sind die Schlüssel heruntergefallen."),
       L("Se ___ rompió la maleta. (ihm)", "le", "ihm → le.", de="Ihm ist der Koffer kaputtgegangen."),
       L("Se nos ___ (acabar) el dinero.", "acabó", "el dinero → Einzahl.", de="Uns ist das Geld ausgegangen."),
       L("¿Se ___ ocurre una idea? (dir)", "te", "dir → te.", de="Fällt dir eine Idee ein?"),
       L("Se me ___ (quedar) el celular en el hotel.", "quedó", "liegen lassen → quedarse.", de="Ich habe das Handy im Hotel liegen lassen."),
       A("»Ich habe aus Versehen das Glas zerbrochen.«", ["Se me rompió el vaso.", "Me rompí el vaso."], 0, "Versehen → se me rompió."),
       U("Mir ist eine Idee gekommen.", ["Se me ocurrió una idea."], "ocurrírsele."),
       B("Uns ist der Bus weggefahren.", ["Se", "nos", "escapó", "el", "autobús."], "se nos escapó.")],
      typische_fehler=["*Se me olvidé* – das Verb passt zur Sache: **Se me olvidó** (el libro).", "*Me se cayó* – Reihenfolge: immer **se** zuerst: *Se me cayó*."],
      denkfrage=("»Se me rompió el plato.« Wer ist schuld?", ["niemand richtig – es ist mir passiert", "ich, mit Absicht"], 0)),

    G("g17", "Gefühle über Vergangenes: me dolió que no vinieras", "Gefühlsverben in der Vergangenheit und mit Perfekt.",
      "Gefühle verlangen den Subjuntivo (B1). Jetzt kommen alle Zeiten zusammen:\n\n"
      "| Gefühl | worüber | Beispiel |\n|---|---|---|\n| jetzt | jetzt / später | *Me molesta que **llegues** tarde.* |\n| jetzt | gerade geschehen | *Me molesta que **hayas llegado** tarde.* |\n"
      "| damals | damals | *Me molestó que **llegaras** tarde.* |\n| damals | noch früher | *Me molestó que no me **hubieras avisado**.* |\n\n"
      "Typische Verben: *me alegra, me molesta, me duele, me sorprende, me decepciona, siento, lamento, me da pena, me da rabia*.\n\n"
      "Ist das Subjekt **gleich**, steht der Infinitiv: *Siento **no haber venido**.* – Es tut mir leid, nicht gekommen zu sein. (ich – ich) / *Siento que **no hayas venido**.* (ich – du)",
      [("Me dolió que no me lo contaras.", "Es hat mir wehgetan, dass du es mir nicht erzählt hast."), ("Me sorprendió que estuviera tan tranquilo.", "Es hat mich überrascht, dass er so ruhig war."),
       ("Siento que hayas tenido que esperar.", "Es tut mir leid, dass du warten musstest."), ("Lamento no haberte llamado.", "Ich bedaure, dich nicht angerufen zu haben.")],
      [L("Me molestó que ___ (tú, llegar) tarde.", "llegaras", "Vergangenheit → imperfecto de subjuntivo.", de="Es hat mich gestört, dass du zu spät gekommen bist."),
       L("Me alegra que ___ (tú, venir) hoy.", "hayas venido", "gerade geschehen.", de="Es freut mich, dass du heute gekommen bist."),
       L("Me sorprendió que no me ___ (ellos, invitar).", "invitaran", "sorprendió → invitaran.", de="Es überraschte mich, dass sie mich nicht eingeladen haben."),
       L("Siento no ___ venido.", "haber", "gleiches Subjekt → Infinitiv.", de="Es tut mir leid, nicht gekommen zu sein."),
       L("Me decepcionó que no me ___ (él, avisar) antes.", "hubiera avisado", "noch früher → hubiera.", de="Es enttäuschte mich, dass er mir nicht vorher Bescheid gegeben hatte."),
       A("»Es tut mir leid, dass ich dich gestört habe.«", ["Siento haberte molestado.", "Siento que te haya molestado."], 0, "ich – ich → Infinitiv."),
       A("»Es hat mich gefreut, dass ihr gekommen seid.«", ["Me alegró que vinierais.", "Me alegró que vinieran."], 1, "Lateinamerika: ustedes → vinieran."),
       U("Es hat mir wehgetan, dass du nicht angerufen hast.", ["Me dolió que no llamaras.", "Me dolió que no me llamaras."], "dolió → llamaras."),
       B("Es überraschte mich, dass er so ehrlich war.", ["Me", "sorprendió", "que", "fuera", "tan", "sincero."], "fuera.")],
      typische_fehler=["*Me molestó que llegas tarde* – Zeiten anpassen: **que llegaras**."]),

    G("g18", "Kleine Wörter, große Wirkung: acordar – acordarse, quedar – quedarse", "Verben, die mit se oder Präposition etwas anderes heißen.",
      "Viele Verben ändern ihre Bedeutung durch **se** oder eine **Präposition**:\n\n"
      "| ohne | mit se / Präposition |\n|---|---|\n| **acordar** – vereinbaren | **acordarse de** – sich erinnern an |\n| **quedar** – sich verabreden; übrig sein; stehen (Kleidung) | **quedarse** – bleiben |\n"
      "| **quedar en** – ausmachen | **quedarse con** – behalten |\n| **llevar** – tragen, bringen | **llevarse** – mitnehmen; **llevarse bien** – sich verstehen |\n"
      "| **parecer** – scheinen | **parecerse a** – ähneln |\n| **dormir** – schlafen | **dormirse** – einschlafen |\n| **ir** – gehen (zu) | **irse** – weggehen |\n"
      "| **negar** – leugnen | **negarse a** – sich weigern |\n| **ocupar** – besetzen | **ocuparse de** – sich kümmern um |\n| **despedir** – entlassen | **despedirse de** – sich verabschieden |\n\n"
      "- ***Acordamos** vernos el lunes, pero no **me acordé**.* – Wir haben vereinbart, uns Montag zu sehen, aber ich habe nicht daran gedacht.\n"
      "- ***Quedamos** a las ocho. Yo **me quedo** en casa.* – Wir sind um acht verabredet. Ich bleibe zu Hause. In Lateinamerika sagt man für Verabredungen oft auch: *Nos vemos a las ocho.*",
      [("¿Te acuerdas de Carmen?", "Erinnerst du dich an Carmen?"), ("Quedamos en llamarnos mañana.", "Wir haben ausgemacht, uns morgen anzurufen."),
       ("Me quedo con esta camisa.", "Ich nehme dieses Hemd (behalte es)."), ("Se parece mucho a su padre.", "Er ähnelt seinem Vater sehr.")],
      [L("¿Te ___ de mí? (erinnern)", "acuerdas", "acordarse de.", de="Erinnerst du dich an mich?"),
       L("Los dos países ___ un tratado. (vereinbarten)", "acordaron", "acordar = vereinbaren.", de="Die beiden Länder vereinbarten einen Vertrag."),
       L("Hoy me ___ en casa. (bleibe)", "quedo", "quedarse = bleiben.", de="Heute bleibe ich zu Hause."),
       L("¿A qué hora ___? (sind wir verabredet)", "quedamos", "quedar = sich verabreden.", de="Um wie viel Uhr treffen wir uns?"),
       L("Me ___ en el autobús. (schlief ein)", "dormí", "dormirse = einschlafen.", de="Ich bin im Bus eingeschlafen."),
       L("Se ___ a pagar la multa. (weigerte sich)", "negó", "negarse a.", de="Er weigerte sich, die Strafe zu zahlen."),
       A("»Mir steht der Rock nicht.«", ["La falda no me queda bien.", "La falda no me quedo bien."], 0, "quedar bien = gut stehen."),
       A("»Ich verstehe mich gut mit ihr.«", ["Me llevo bien con ella.", "Llevo bien con ella."], 0, "llevarse bien con."),
       B("Ich kümmere mich um die Tickets.", ["Yo", "me", "ocupo", "de", "los", "boletos."], "ocuparse de.")],
      typische_fehler=["*Me acuerdo el nombre* – mit de: **Me acuerdo del nombre** (oder ohne se: *Recuerdo el nombre*).", "*Me quedo a las ocho con Ana* – verabreden ohne se: **Quedo con Ana a las ocho**."]),

    G("g19", "Was gesagt wurde: indirekte Rede in der Vergangenheit", "Dijo que vendría, que había llegado, que estaba cansado.",
      "Auf B1 hast du die indirekte Rede mit *dice que* gelernt. Steht das Einleitungsverb in der **Vergangenheit** (*dijo, explicó, aseguró*), verschieben sich die Zeiten:\n\n"
      "| direkt | indirekt (dijo que …) |\n|---|---|\n| Präsens: *Estoy cansado.* | imperfecto: *estaba cansado* |\n| indefinido / perfecto: *Llegué / He llegado.* | pluscuamperfecto: *había llegado* |\n"
      "| Futur: *Vendré.* | Konditional: *vendría* |\n| ir a: *Voy a llamar.* | *iba a llamar* |\n| imperfecto: *Vivía allí.* | bleibt: *vivía allí* |\n\n"
      "Auch Orts- und Zeitangaben ändern sich oft: *hoy → ese día, mañana → al día siguiente, aquí → allí, ayer → el día anterior*.\n\n"
      "Einleitungsverben für Abwechslung: *explicar, asegurar, contar, comentar, reconocer, alegar, añadir, prometer, admitir*.",
      [("Dijo que estaba cansado.", "Er sagte, er sei müde."), ("Me aseguró que la maleta llegaría al día siguiente.", "Er versicherte mir, der Koffer würde am nächsten Tag ankommen."),
       ("Explicaron que el avión había tenido un problema.", "Sie erklärten, das Flugzeug habe ein Problem gehabt."), ("Prometió que iba a llamarme.", "Er versprach, mich anzurufen.")],
      [L("»Tengo hambre.« → Dijo que ___ hambre.", "tenía", "Präsens → imperfecto.", de="Er sagte, er habe Hunger."),
       L("»Llegaré tarde.« → Dijo que ___ tarde.", "llegaría", "Futur → Konditional.", de="Er sagte, er würde spät kommen."),
       L("»He perdido el pasaporte.« → Dijo que ___ perdido el pasaporte.", "había", "perfecto → pluscuamperfecto.", de="Er sagte, er habe den Pass verloren."),
       L("»Voy a llamar.« → Dijo que ___ a llamar.", "iba", "ir a → iba a.", de="Er sagte, er würde anrufen."),
       L("»Mañana vuelvo.« → Dijo que al día ___ volvía.", "siguiente", "mañana → al día siguiente.", de="Er sagte, er komme am nächsten Tag zurück."),
       L("»El vuelo salió a las tres.« → Explicaron que el vuelo ___ salido a las tres.", "había", "indefinido → había + Partizip.", de="Sie erklärten, der Flug sei um drei abgeflogen."),
       A("»No sé nada.« → Dijo que …", ["no sabía nada", "no supo nada"], 0, "Präsens → imperfecto."),
       U("Sie versicherte mir, dass sie kommen würde.", ["Me aseguró que vendría.", "Ella me aseguró que vendría."], "vendría."),
       B("Er erklärte, dass der Bus voll war.", ["Explicó", "que", "el", "autobús", "estaba", "lleno."], "estaba.")],
      typische_fehler=["*Dijo que vendrá* – nach einer Vergangenheit: **vendría** (außer es gilt noch ausdrücklich)."]),

    G("g20", "Bitten weitergeben: me pidió que fuera puntual", "Aufforderungen in der indirekten Rede.",
      "Wird eine **Aufforderung** weitergegeben (Imperativ, Bitte, Rat), steht im Nebensatz der **Subjuntivo**:\n\n"
      "| direkt | Einleitung im Präsens | Einleitung in der Vergangenheit |\n|---|---|---|\n| *»¡Ven!«* | *Dice que **vengas**.* | *Dijo que **vinieras**.* |\n"
      "| *»No llegues tarde.«* | *Me pide que no **llegue** tarde.* | *Me pidió que no **llegara** tarde.* |\n\n"
      "Typische Verben: *pedir, decir, rogar, recomendar, aconsejar, sugerir, proponer, advertir, ordenar, encargar, insistir en, exigir*.\n\n"
      "Beachte den Unterschied bei **decir**:\n- *Me dijo que **estaba** cansado.* – Er sagte, er sei müde. (Information → Indikativ)\n- *Me dijo que **estuviera** tranquilo.* – Er sagte, ich solle ruhig sein. (Aufforderung → Subjuntivo)",
      [("La guía nos pidió que fuéramos puntuales.", "Die Reiseleiterin bat uns, pünktlich zu sein."), ("Me recomendó que probara el sancocho.", "Er empfahl mir, den Sancocho zu probieren."),
       ("Dice Carmen que la llames.", "Carmen sagt, du sollst sie anrufen."), ("El médico me advirtió que no tomara el sol.", "Der Arzt warnte mich, nicht in die Sonne zu gehen.")],
      [L("»Llámame.« → Me dice que lo ___.", "llame", "Aufforderung, Präsens → Subj. Präsens.", de="Er sagt, ich soll ihn anrufen."),
       L("»Llámame.« → Me dijo que lo ___.", "llamara", "Aufforderung, Vergangenheit → imperfecto de subjuntivo.", de="Er sagte, ich solle ihn anrufen."),
       L("La guía nos pidió que no ___ (nosotros, llegar) tarde.", "llegáramos", "pidió → llegáramos.", de="Die Reiseleiterin bat uns, nicht zu spät zu kommen."),
       L("Me recomendó que ___ (yo, tomar) un taxi.", "tomara", "recomendar que.", de="Er empfahl mir, ein Taxi zu nehmen."),
       L("Me dijo que ___ (él, estar) enfermo. (Information)", "estaba", "Information → Indikativ.", de="Er sagte, er sei krank."),
       L("Me dijo que ___ (yo, estar) tranquilo. (Aufforderung)", "estuviera", "Aufforderung → Subjuntivo.", de="Er sagte, ich solle ruhig bleiben."),
       A("»Er schlug vor, dass wir mit dem Boot fahren.«", ["Propuso que fuéramos en barco.", "Propuso que íbamos en barco."], 0, "Vorschlag → Subjuntivo."),
       U("Sie bat mich, ihr Kaffee zu kaufen.", ["Me pidió que le comprara café.", "Ella me pidió que le comprara café."], "comprara."),
       B("Er riet uns, nicht nachts zu fahren.", ["Nos", "aconsejó", "que", "no", "viajáramos", "de", "noche."], "aconsejó → viajáramos.")],
      typische_fehler=["*Me pidió que lo llamo* – Bitte → Subjuntivo: **que lo llamara**."]),

    G("g21", "Verbalperiphrasen: acabar de, volver a, dejar de, estar a punto de", "Kleine Verbgruppen mit großer Bedeutung.",
      "Spanisch drückt viele Feinheiten mit **Verb + Präposition + Infinitiv** aus:\n\n"
      "| Periphrase | Bedeutung | Beispiel |\n|---|---|---|\n| **acabar de** | gerade eben | *Acabo de llegar.* – Ich bin gerade angekommen. |\n| **volver a** | wieder, noch einmal | *Volví a llamar.* – Ich rief noch einmal an. |\n"
      "| **dejar de** | aufhören | *Dejó de fumar.* – Er hat aufgehört zu rauchen. |\n| **estar a punto de** | kurz davor | *Estaba a punto de salir.* – Ich wollte gerade gehen. |\n| **ponerse a** | anfangen (plötzlich) | *Se puso a llover.* – Es fing an zu regnen. |\n"
      "| **echarse a** | losbrechen (lachen, weinen, laufen) | *Se echó a reír.* |\n| **llegar a** | es schaffen, so weit kommen | *Llegó a ser director.* |\n| **tardar en** | lange brauchen | *Tardó en contestar.* |\n"
      "| **acabar por** / **terminar por** | schließlich | *Acabó por aceptar.* |\n| **seguir sin** | immer noch nicht | *Sigo sin entenderlo.* |\n| **tener que ver con** | zu tun haben mit | |\n\n"
      "Achtung: *acabar de* im **imperfecto** heißt »gerade eben (damals)«: *Acababa de llegar cuando sonó el teléfono.*",
      [("Acabamos de aterrizar.", "Wir sind gerade gelandet."), ("No vuelvas a hacerlo.", "Tu das nicht noch einmal."),
       ("Estaba a punto de llamarte.", "Ich wollte dich gerade anrufen."), ("Sigo sin saber qué pasó.", "Ich weiß immer noch nicht, was passiert ist.")],
      [L("Acabo ___ llegar.", "de", "acabar de.", de="Ich bin gerade angekommen."),
       L("Volví ___ perder las llaves.", "a", "volver a = wieder.", de="Ich habe die Schlüssel wieder verloren."),
       L("Por fin dejó ___ llover.", "de", "dejar de = aufhören.", de="Endlich hat es aufgehört zu regnen."),
       L("Estábamos a punto ___ salir.", "de", "estar a punto de.", de="Wir wollten gerade losgehen."),
       L("De repente se ___ (poner) a llorar.", "puso", "ponerse a.", de="Plötzlich fing sie an zu weinen."),
       L("El taxi tardó mucho ___ llegar.", "en", "tardar en.", de="Das Taxi hat lange gebraucht."),
       A("»Ich verstehe es immer noch nicht.«", ["Sigo sin entenderlo.", "Sigo no entenderlo."], 0, "seguir sin + Infinitiv."),
       U("Er hat aufgehört zu rauchen.", ["Dejó de fumar.", "Ha dejado de fumar."], "dejar de."),
       B("Alle lachten los.", ["Todos", "se", "echaron", "a", "reír."], "echarse a.")],
      typische_fehler=["*Acabo llegar* – die Präposition ist Pflicht: **Acabo de llegar**.", "*Volví de llamar* – »wieder« heißt **volver a**."]),

    G("g22", "Bewerten: es lógico que, me parece bien que, no es que … sino que", "Meinungen differenziert ausdrücken.",
      "Wer etwas **bewertet**, nutzt den Subjuntivo – auch wenn es eine Tatsache ist:\n\n"
      "- ***Es lógico que** la gente **proteste**.* – Es ist verständlich, dass die Leute protestieren.\n- ***Me parece bien que** **hayan bajado** los precios.* – Ich finde es gut, dass die Preise gesunken sind.\n"
      "- ***Es una vergüenza que** **haya** tanta pobreza.* – Es ist eine Schande, dass es so viel Armut gibt.\n\n"
      "Typisch: *es lógico / normal / increíble / injusto / inaceptable / una pena / una vergüenza que; me parece bien / mal / fatal que; (no) está bien que*.\n\n"
      "Aber: Ausdrücke der **Gewissheit** stehen mit Indikativ: *Es verdad / Está claro / Es evidente que **hay** problemas.* Verneint wieder Subjuntivo: *No está claro que **haya** problemas.*\n\n"
      "**Etwas richtigstellen:** ***No es que** + Subjuntivo, **sino que** + Indikativ*: *No es que no **quiera**, sino que no **puedo**.* – Es ist nicht so, dass ich nicht will, sondern ich kann nicht.",
      [("Me parece injusto que paguen tan poco.", "Ich finde es ungerecht, dass sie so wenig zahlen."), ("Está claro que hay que hacer algo.", "Es ist klar, dass man etwas tun muss."),
       ("No es que sea caro, sino que no lo necesito.", "Es ist nicht so, dass es teuer ist, sondern ich brauche es nicht."), ("Es increíble que todavía exista discriminación.", "Es ist unglaublich, dass es immer noch Diskriminierung gibt.")],
      [L("Es lógico que la gente ___ (estar) enojada.", "esté", "Bewertung → Subjuntivo.", de="Es ist verständlich, dass die Leute verärgert sind."),
       L("Está claro que ___ (haber) un problema.", "hay", "Gewissheit → Indikativ.", de="Es ist klar, dass es ein Problem gibt."),
       L("No está claro que ___ (haber) un problema.", "haya", "verneint → Subjuntivo.", de="Es ist nicht klar, dass es ein Problem gibt."),
       L("Me parece fatal que no ___ (ellos, votar).", "voten", "me parece fatal que.", de="Ich finde es furchtbar, dass sie nicht wählen gehen."),
       L("No es que no ___ (yo, querer), sino que no puedo.", "quiera", "no es que + Subjuntivo.", de="Nicht dass ich nicht will, ich kann nicht."),
       L("Es una vergüenza que ___ (haber) tanta corrupción.", "haya", "Bewertung.", de="Es ist eine Schande, dass es so viel Korruption gibt."),
       A("»Es ist offensichtlich, dass er lügt.«", ["Es evidente que miente.", "Es evidente que mienta."], 0, "Gewissheit → Indikativ."),
       U("Ich finde es gut, dass du kommst.", ["Me parece bien que vengas."], "me parece bien que + Subjuntivo."),
       B("Es ist ungerecht, dass sie so wenig verdienen.", ["Es", "injusto", "que", "ganen", "tan", "poco."], "Subjuntivo.")],
      typische_fehler=["*Es normal que tienes miedo* – Bewertung: **que tengas miedo**.", "*Es verdad que sea así* – Gewissheit: **que es así**."]),

    G("g23", "por und para vertieft: Wendungen", "por si acaso, para colmo, por poco, estar por …",
      "Die Grundregeln kennst du (para: Ziel, Zweck, Empfänger, Frist; por: Grund, Weg, Tausch, Mittel, Zeitraum). Auf B2 kommen viele **feste Wendungen** dazu, die man als Ganzes lernt:\n\n"
      "| mit por | | mit para | |\n|---|---|---|---|\n| por si acaso | für alle Fälle | para colmo | obendrein |\n| por lo visto | anscheinend | para nada | überhaupt nicht |\n"
      "| por poco | beinahe | para siempre | für immer |\n| por lo menos | wenigstens | para entonces | bis dahin |\n| por casualidad | zufällig | para mí | meiner Meinung nach |\n| por cierto | übrigens | estar para | gleich … wollen; in Stimmung sein |\n| por mucho que | so sehr auch | | |\n\n"
      "**estar por** + Infinitiv: noch zu tun sein (*La casa está por pintar*) oder kurz davor sein (*Estoy por irme*).\n**estar para**: in Stimmung sein (*No estoy para bromas* – mir ist nicht nach Scherzen).\n\n"
      "**por poco** steht mit Präsens, meint aber Vergangenheit: *Por poco **pierdo** el avión.* – Beinahe hätte ich das Flugzeug verpasst.",
      [("Llévate el paraguas por si acaso.", "Nimm für alle Fälle den Schirm mit."), ("Por poco me caigo.", "Beinahe wäre ich hingefallen."),
       ("No estoy para bromas.", "Mir ist nicht nach Scherzen."), ("Para colmo, se fue la luz.", "Zu allem Übel fiel auch noch der Strom aus.")],
      [L("Llévate agua por si ___.", "acaso", "por si acaso.", de="Nimm für alle Fälle Wasser mit."),
       L("Por ___ visto, no viene nadie.", "lo", "por lo visto = anscheinend.", de="Anscheinend kommt niemand."),
       L("___ poco pierdo el autobús.", "Por", "por poco + Präsens.", de="Beinahe hätte ich den Bus verpasst."),
       L("No me gustó ___ nada.", "para", "para nada.", de="Es hat mir überhaupt nicht gefallen."),
       L("Llovía y, para ___, no teníamos paraguas.", "colmo", "para colmo.", de="Es regnete, und obendrein hatten wir keinen Schirm."),
       L("El informe todavía está ___ hacer.", "por", "estar por = noch zu tun.", de="Der Bericht muss noch geschrieben werden."),
       A("»Mir ist nicht nach Feiern.«", ["No estoy para fiestas.", "No estoy por fiestas."], 0, "estar para = in Stimmung sein."),
       U("Ruf mich wenigstens an.", ["Por lo menos llámame.", "Llámame por lo menos."], "por lo menos."),
       B("Ich habe ihn zufällig gesehen.", ["Lo", "vi", "por", "casualidad."], "por casualidad.")],
      typische_fehler=["*para si acaso* – richtig: **por si acaso**."]),

    G("g24", "Kürzer sagen mit Infinitiv: al llegar, de seguir así", "Nebensätze durch Infinitiv ersetzen.",
      "Gute Sprecher verkürzen Nebensätze mit **Präposition + Infinitiv**:\n\n"
      "| Form | Bedeutung | Beispiel |\n|---|---|---|\n| **al** + Inf. | als, wenn, beim | ***Al llegar**, llámame.* – Wenn du ankommst, ruf an. |\n| **de** + Inf. | wenn (Bedingung) | ***De seguir así**, habrá problemas.* – Wenn es so weitergeht … |\n"
      "| **de** + haber + Partizip | wenn … hätte | ***De haberlo sabido**, …* – Hätte ich es gewusst … |\n| **nada más** + Inf. | gleich nach | ***Nada más llegar**, se durmió.* |\n| **con** + Inf. | allein dadurch, dass | ***Con llamar**, basta.* – Es reicht anzurufen. |\n"
      "| **sin** + Inf. | ohne zu | *Se fue **sin pagar**.* |\n| **antes de / después de** + Inf. | bevor / nachdem | ***Después de comer**, dormimos.* |\n\n"
      "Das Subjekt ist meist dasselbe wie im Hauptsatz. Ist es anders, kann man es nachstellen: *Al **llegar el tren**, todos subieron.* – Als der Zug kam, stiegen alle ein.",
      [("Al salir del hotel, vi a Luis.", "Als ich aus dem Hotel kam, sah ich Luis."), ("De seguir lloviendo, cancelaremos la excursión.", "Wenn es weiter regnet, sagen wir den Ausflug ab."),
       ("Nada más aterrizar, encendí el celular.", "Gleich nach der Landung schaltete ich das Handy ein."), ("Con decirme la verdad, me basta.", "Mir reicht es, wenn du mir die Wahrheit sagst.")],
      [L("___ llegar al aeropuerto, llámame. (wenn)", "Al", "al + Infinitiv.", de="Wenn du am Flughafen ankommst, ruf mich an."),
       L("___ seguir así, perderemos el vuelo. (wenn)", "De", "de + Infinitiv = Bedingung.", de="Wenn es so weitergeht, verpassen wir den Flug."),
       L("Nada ___ entrar, se quitó los zapatos.", "más", "nada más + Infinitiv.", de="Gleich nach dem Eintreten zog er die Schuhe aus."),
       L("Se fue ___ despedirse.", "sin", "sin + Infinitiv.", de="Er ging, ohne sich zu verabschieden."),
       L("Al ___ (abrir) la puerta, vi el desorden.", "abrir", "al + Infinitiv.", de="Als ich die Tür öffnete, sah ich die Unordnung."),
       L("De ___ sabido, te habría ayudado.", "haberlo", "de + haber + Partizip.", de="Hätte ich es gewusst, hätte ich dir geholfen."),
       A("»Al ver el precio, me fui.« heißt …", ["Als ich den Preis sah, ging ich.", "Um den Preis zu sehen, ging ich."], 0, "al + Inf. = als."),
       U("Bevor du gehst, mach das Licht aus.", ["Antes de irte, apaga la luz.", "Antes de salir, apaga la luz."], "antes de + Infinitiv."),
       B("Es reicht, ein bisschen jeden Tag zu lernen.", ["Con", "estudiar", "un", "poco", "cada", "día,", "basta."], "con + Infinitiv.")],
      typische_fehler=["*Al llegué* – nach al steht immer der Infinitiv: **Al llegar**."]),

    G("g25", "Gerundio und Partizip als Satzverkürzung", "Habiendo vivido …, una vez terminado …",
      "Im Erzählen und Schreiben ersetzt das **Gerundio** oft einen Nebensatz:\n\n"
      "- Art und Weise / gleichzeitig: *Llegó **corriendo**.* – Er kam angerannt.\n- Grund: ***Siendo** tan tarde, nos fuimos.* – Da es so spät war, gingen wir.\n- Bedingung: ***Estudiando** un poco, lo lograrás.* – Wenn du ein bisschen lernst, schaffst du es.\n"
      "- Vorzeitigkeit mit **habiendo** + Partizip: ***Habiendo vivido** la dictadura, valora la libertad.* – Da sie die Diktatur erlebt hat, schätzt sie die Freiheit.\n\n"
      "Das **Partizip** allein (meist mit *una vez*) zeigt eine abgeschlossene Handlung: ***Una vez terminada** la guerra, el país se independizó.* – Nach Ende des Krieges … Das Partizip passt sich an (*terminada – la guerra*).\n\n"
      "**Vorsicht:** Das Gerundio darf keine **Folge danach** ausdrücken. Falsch: *Hubo un accidente, muriendo tres personas.* Richtig: *…, **y murieron** tres personas.*",
      [("Siguiendo las huellas de los taínos, llegamos a una cueva.", "Den Spuren der Taínos folgend, gelangten wir zu einer Höhle."), ("Habiendo perdido el tren, tomamos un taxi.", "Da wir den Zug verpasst hatten, nahmen wir ein Taxi."),
       ("Una vez fundada la ciudad, llegaron más colonos.", "Nachdem die Stadt gegründet war, kamen mehr Siedler."), ("Hablando se entiende la gente.", "Durch Reden verstehen sich die Leute.")],
      [L("Llegó ___ (correr).", "corriendo", "Art und Weise → Gerundio.", de="Er kam angerannt."),
       L("___ (ser) tan tarde, decidimos quedarnos.", "Siendo", "Grund → Gerundio.", de="Da es so spät war, beschlossen wir zu bleiben."),
       L("___ vivido allí diez años, conoce bien la ciudad.", "Habiendo", "vorher → habiendo + Partizip.", de="Da er zehn Jahre dort gelebt hat, kennt er die Stadt gut."),
       L("Una vez ___ (terminar) la cena, salimos.", "terminada", "Partizip passt zu la cena.", de="Nachdem das Abendessen beendet war, gingen wir hinaus."),
       L("___ (practicar) cada día, aprenderás rápido.", "Practicando", "Bedingung → Gerundio.", de="Wenn du jeden Tag übst, lernst du schnell."),
       A("Welcher Satz ist richtig?", ["Hubo un accidente y murieron tres personas.", "Hubo un accidente, muriendo tres personas."], 0, "Gerundio nie für Folge danach."),
       A("»Una vez firmados los contratos …« – warum firmados?", ["passt zu los contratos", "steht immer auf -os"], 0, "Partizip passt sich an."),
       U("Da wir den Bus verpasst hatten, gingen wir zu Fuß.", ["Habiendo perdido el autobús, fuimos a pie.", "Como habíamos perdido el autobús, fuimos a pie."], "habiendo + Partizip."),
       B("Er kam singend herein.", ["Entró", "cantando."], "Gerundio.")],
      typische_fehler=["Gerundio für eine spätere Folge (*…, causando daños*) wird in Nachrichten oft benutzt, gilt aber als Fehler. Besser: **y causó daños**."]),

    G("g26", "Hervorheben: Fue ella quien …, Lo que me gusta es …", "Spaltsätze – den wichtigen Teil betonen.",
      "Im Deutschen betont man mit der Stimme: »**Sie** hat es geschrieben.« Im Spanischen baut man den Satz um (**Spaltsatz**):\n\n"
      "**ser + betonter Teil + quien / que / donde / cuando / como**\n\n"
      "- *Fue **ella quien** escribió la canción.* – Sie war es, die das Lied geschrieben hat.\n- *Es **aquí donde** nació el merengue.* – Hier ist es, wo der Merengue entstand.\n"
      "- *Fue **en 1844 cuando** el país se independizó.* – 1844 war es, als …\n- *Es **así como** se hace.* – So macht man das.\n\n"
      "**Lo que … es …** hebt eine Sache hervor:\n- ***Lo que** más me gusta **es** la melodía.* – Was mir am besten gefällt, ist die Melodie.\n- ***Lo que** quiero **es** descansar.* – Was ich will, ist mich ausruhen.\n\n"
      "Für Personen in der Mehrzahl: *Fueron **ellos quienes** / **los que** …*\n\nDie Zeit von *ser* passt sich meist an: *Fue … quien escribió* / *Es … quien escribe*.",
      [("Fue mi abuela quien me enseñó a cocinar.", "Es war meine Großmutter, die mir das Kochen beigebracht hat."), ("Lo que necesito es un café.", "Was ich brauche, ist ein Kaffee."),
       ("Es en el norte donde se cultiva el cacao.", "Im Norden wird der Kakao angebaut."), ("Fueron los vecinos los que llamaron a la policía.", "Es waren die Nachbarn, die die Polizei riefen.")],
      [L("Fue ella ___ escribió la carta.", "quien", "Person → quien.", de="Sie war es, die den Brief geschrieben hat."),
       L("Es aquí ___ nació mi padre.", "donde", "Ort → donde.", de="Hier ist mein Vater geboren."),
       L("Fue en verano ___ nos conocimos.", "cuando", "Zeit → cuando.", de="Im Sommer haben wir uns kennengelernt."),
       L("___ que más me gusta es el ritmo.", "Lo", "lo que … es.", de="Was mir am besten gefällt, ist der Rhythmus."),
       L("Lo que quiero ___ dormir.", "es", "lo que … es.", de="Was ich will, ist schlafen."),
       L("Fueron mis padres ___ me lo regalaron.", "quienes", "Mehrzahl → quienes.", de="Meine Eltern waren es, die es mir geschenkt haben."),
       A("»So kocht man Reis.« (betont)", ["Es así como se cocina el arroz.", "Es así que se cocina el arroz."], 0, "Art und Weise → como."),
       U("Was ich brauche, ist Ruhe.", ["Lo que necesito es tranquilidad.", "Lo que necesito es calma."], "lo que … es."),
       B("Er war es, der angerufen hat.", ["Fue", "él", "quien", "llamó."], "fue … quien.")],
      typische_fehler=["*Es aquí que vivo* – für Orte im Standardspanisch: **Es aquí donde vivo**."]),

    G("g27", "Erzählen mit allen Zeiten", "indefinido, imperfecto, pluscuamperfecto zusammen.",
      "Eine gute Geschichte braucht alle drei Vergangenheiten:\n\n"
      "| Zeit | Rolle | Beispiel |\n|---|---|---|\n| **imperfecto** | Bühne, Hintergrund | *Era una noche oscura. Llovía.* |\n| **indefinido** | Handlung, was dann passierte | *De golpe, alguien llamó a la puerta.* |\n"
      "| **pluscuamperfecto** | was vorher schon passiert war | *El pescador **había salido** al mar tres días antes.* |\n\n"
      "Dazu Erzählwörter: *érase una vez, cuenta la leyenda que, un día, de golpe, entonces, al rato, mientras tanto, a fin de cuentas*.\n\n"
      "In Nacherzählungen von Büchern und Filmen benutzt man oft das **Präsens** (historisches Präsens): *La protagonista **vuelve** a su pueblo y **descubre** que …* Das ist lebendig und einfacher.",
      [("Érase una vez un pescador que vivía junto al mar.", "Es war einmal ein Fischer, der am Meer lebte."), ("Cuando llegó, todos se habían ido.", "Als er ankam, waren alle schon gegangen."),
       ("Mientras la familia dormía, la tormenta destruyó el barco.", "Während die Familie schlief, zerstörte der Sturm das Boot."), ("La novela narra cómo una familia emigra a Nueva York.", "Der Roman erzählt, wie eine Familie nach New York auswandert.")],
      [L("___ (ser) una noche tranquila.", "Era", "Hintergrund → imperfecto.", de="Es war eine ruhige Nacht."),
       L("De golpe, alguien ___ (llamar) a la puerta.", "llamó", "Handlung → indefinido.", de="Plötzlich klopfte jemand an die Tür."),
       L("Cuando llegué, la fiesta ya ___ (terminar).", "había terminado", "vorher → pluscuamperfecto.", de="Als ich ankam, war die Party schon vorbei."),
       L("Mientras ___ (nosotros, cenar), se fue la luz.", "cenábamos", "lief gerade → imperfecto.", de="Während wir zu Abend aßen, fiel der Strom aus."),
       L("Nadie sabía que el viejo ___ (esconder) el tesoro años antes.", "había escondido", "vorher → pluscuamperfecto.", de="Niemand wusste, dass der Alte den Schatz Jahre zuvor versteckt hatte."),
       L("Cuenta la ___ que en el lago vive un espíritu.", "leyenda", "Erzählformel.", de="Die Sage erzählt, dass im See ein Geist lebt."),
       A("»Er war müde, weil er schlecht geschlafen hatte.«", ["Estaba cansado porque había dormido mal.", "Estuvo cansado porque dormía mal."], 0, "Zustand + vorher."),
       U("Es war einmal eine Prinzessin.", ["Érase una vez una princesa.", "Había una vez una princesa."], "érase / había una vez."),
       B("Als ich ankam, war der Bus schon abgefahren.", ["Cuando", "llegué,", "el", "autobús", "ya", "había", "salido."], "pluscuamperfecto.")],
      typische_fehler=["Alles im indefinido erzählen – Beschreibungen und Hintergrund brauchen das **imperfecto**."]),

    G("g28", "Gesprächswörter: o sea, pues, bueno, la verdad es que", "Was Muttersprachler ständig sagen.",
      "Diskursmarker machen dein Spanisch natürlich. Sie tragen kaum Inhalt, aber sie **gliedern** und **geben Zeit zum Denken**:\n\n"
      "| Wort | Funktion | Beispiel |\n|---|---|---|\n| **bueno** | Übergang, Zustimmung, »na ja« | *Bueno, ¿empezamos?* |\n| **pues** | Antwortbeginn, »also, tja« | *—¿Vienes? —Pues no sé.* |\n"
      "| **o sea** | Umformulieren, Schluss | *O sea, que no vienes.* |\n| **es decir** | genauer sagen (neutraler) | *el lunes, es decir, en tres días* |\n| **la verdad es que** | ehrlich gesagt | *La verdad es que no me gusta.* |\n"
      "| **a ver** | Aufmerksamkeit, »mal sehen« | *A ver, explícame.* |\n| **en fin** | Abschluss, »na ja« | *En fin, ya veremos.* |\n| **total, que** | Ergebnis einer Geschichte | *Total, que perdimos el vuelo.* |\n"
      "| **por cierto** | Themenwechsel, »übrigens« | *Por cierto, ¿viste a Ana?* |\n| **de hecho** | Bestätigung, »tatsächlich« | *De hecho, ya lo sabía.* |\n| **¿sabes? / ¿no?** | Rückversicherung | *Es raro, ¿no?* |\n\n"
      "Tipp: Ein ruhiges *Pues…* oder *A ver…* klingt viel natürlicher als »ähm«.",
      [("Pues, la verdad es que no me acuerdo.", "Tja, ehrlich gesagt erinnere ich mich nicht."), ("O sea, que tenemos que esperar.", "Wir müssen also warten."),
       ("Total, que llegamos a las tres de la mañana.", "Am Ende kamen wir jedenfalls um drei Uhr morgens an."), ("Por cierto, ¿cuándo vuelves?", "Übrigens, wann kommst du zurück?")],
      [L("—¿Te gustó? —___, no mucho. (tja)", "Pues", "Antwortbeginn → pues.", de="Hat es dir gefallen? – Tja, nicht sehr."),
       L("O ___, que no vienes.", "sea", "o sea = also.", de="Du kommst also nicht."),
       L("Llego el lunes, es ___, en tres días.", "decir", "es decir = das heißt.", de="Ich komme Montag, also in drei Tagen."),
       L("Por ___, ¿viste a Luis?", "cierto", "por cierto = übrigens.", de="Übrigens, hast du Luis gesehen?"),
       L("La ___ es que estoy cansado.", "verdad", "la verdad es que.", de="Ehrlich gesagt bin ich müde."),
       L("En ___, ya veremos.", "fin", "en fin = na ja.", de="Na ja, wir werden sehen."),
       A("Am Ende einer Geschichte sagt man …", ["Total, que …", "Por cierto, …"], 0, "total, que = Ergebnis."),
       A("Was klingt natürlicher, wenn du nachdenkst?", ["A ver …", "Ähm …"], 0, "a ver / pues / bueno."),
       B("Na ja, fangen wir an?", ["Bueno,", "¿empezamos?"], "bueno.")],
      typische_fehler=["*o sea* zu oft benutzen – klingt dann wie Füllwort. Abwechseln: *es decir, bueno, pues*."]),

    G("g29", "Wortbildung: des-, in-, re-, -azo, -ada, -dor", "Wörter selbst erschließen.",
      "Mit wenigen Bausteinen verstehst du viele neue Wörter:\n\n"
      "**Vorsilben**\n- **des-** = Gegenteil: *hacer → **des**hacer, conocido → **des**conocido, aparecer → **des**aparecer*\n- **in- / im- / i-** = un-: *cómodo → **in**cómodo, paciente → **im**paciente, legal → **i**legal*\n"
      "- **re-** = wieder, neu: *hacer → **re**hacer, leer → **re**leer*\n\n"
      "**Nachsilben**\n- **-azo** = Schlag oder etwas Großes: *la puerta → el port**azo** (Türknallen), el codo → el cod**azo** (Ellbogenstoß), el golpe → el golp**azo***\n"
      "- **-ada** = Menge oder Handlung: *la cuchara → la cuchar**ada** (Löffel voll), mirar → la mir**ada** (Blick)*\n- **-dor / -dora** = jemand, der etwas tut, oder Gerät: *soñar → el soña**dor**, trabajar → el trabaja**dor**, lavar → la lava**dora***\n"
      "- **-ón** = Vergrößerung oder plötzliche Handlung: *madrugar → el madrug**ón** (sehr frühes Aufstehen), el empuj**ón** (Stoß)*\n- **-ble** = -bar: *imprescindi**ble**, comprensi**ble**, fia**ble***\n\n"
      "**-ito, -ita** (B1) verkleinern; **-ote, -azo** vergrößern: *un perr**azo*** (ein riesiger Hund).",
      [("Todavía no he deshecho la maleta.", "Ich habe den Koffer noch nicht ausgepackt."), ("Se fue dando un portazo.", "Er ging und knallte die Tür zu."),
       ("Añade dos cucharadas de aceite.", "Gib zwei Löffel Öl dazu."), ("Es un trabajador incansable.", "Er ist ein unermüdlicher Arbeiter.")],
      [L("hacer → ___ (rückgängig machen)", "deshacer", "des- = Gegenteil.", de="rückgängig machen / auspacken"),
       L("cómodo → ___ (unbequem)", "incómodo", "in- = un-.", de="unbequem"),
       L("paciente → ___ (ungeduldig)", "impaciente", "vor p: im-.", de="ungeduldig"),
       L("leer → ___ (nochmal lesen)", "releer", "re- = wieder.", de="nochmal lesen"),
       L("la cuchara → la ___ (Löffel voll)", "cucharada", "-ada = Menge.", de="der Löffel voll"),
       L("trabajar → el ___ (Arbeiter)", "trabajador", "-dor = jemand, der …", de="der Arbeiter"),
       A("»el portazo« heißt …", ["das Türknallen", "die kleine Tür"], 0, "-azo = Schlag."),
       A("»inolvidable« heißt …", ["unvergesslich", "vergesslich"], 0, "in- + olvidar + -ble."),
       B("Ich musste alles neu machen.", ["Tuve", "que", "rehacerlo", "todo."], "re- = neu.")],
      typische_fehler=["*inpaciente* – vor p und b wird in- zu **im-**: *impaciente, imposible*."]),

    G("g30", "Formell schreiben: E-Mails und Briefe", "Estimada señora: … Atentamente.",
      "Formelle Mails auf Spanisch folgen festen Formeln:\n\n"
      "**Anrede** (mit **Doppelpunkt**, nicht Komma):\n- *Estimado señor Pérez:* / *Estimada señora Gómez:*\n- unbekannt: *Estimados señores:* / *A quien corresponda:*\n\n"
      "**Einstieg:**\n- *Me dirijo a usted para …* – Ich wende mich an Sie, um …\n- *Le escribo para informarle / solicitar / reclamar …*\n- *En relación con su correo del 3 de mayo, …* – Bezugnehmend auf …\n\n"
      "**Bitten (höflich mit Konditional / Subjuntivo):**\n- *Le agradecería que me enviara …* – Ich wäre Ihnen dankbar, wenn Sie mir … schicken würden.\n- *Le ruego que me responda a la mayor brevedad.*\n\n"
      "**Anhang:** *Le adjunto …* / *Encontrará adjunto …*\n\n"
      "**Schluss:**\n- *Quedo a la espera de su respuesta.* – Ich freue mich auf Ihre Antwort.\n- *Le agradezco de antemano su atención.*\n- *Atentamente,* (sehr formell) / *Saludos cordiales,* / *Cordialmente,* (freundlich)\n\n"
      "Durchgehend **usted** (le, su) – nicht zwischen tú und usted wechseln.",
      [("Estimada señora Gómez:", "Sehr geehrte Frau Gómez,"), ("Le escribo para solicitar información sobre el curso.", "Ich schreibe Ihnen, um Informationen über den Kurs anzufragen."),
       ("Le agradecería que me confirmara la reserva.", "Ich wäre Ihnen dankbar, wenn Sie mir die Reservierung bestätigen würden."), ("Quedo a la espera de su respuesta. Atentamente, Daniel Weber", "Ich freue mich auf Ihre Antwort. Mit freundlichen Grüßen, Daniel Weber")],
      [L("Estimado señor Pérez___", ":", "Anrede mit Doppelpunkt.", de="Sehr geehrter Herr Pérez,"),
       L("Le ___ para informarle de un problema.", "escribo", "Le escribo para …", de="Ich schreibe Ihnen, um Sie über ein Problem zu informieren."),
       L("Le agradecería que me ___ (enviar) el contrato.", "enviara", "agradecería → imperfecto de subjuntivo.", de="Ich wäre Ihnen dankbar, wenn Sie mir den Vertrag schicken würden."),
       L("Le ___ el documento. (anbei)", "adjunto", "adjuntar.", de="Anbei sende ich Ihnen das Dokument."),
       L("Quedo a la ___ de su respuesta.", "espera", "Schlussformel.", de="Ich freue mich auf Ihre Antwort."),
       L("Le ruego que me ___ (responder) pronto.", "responda", "ruego que + Subjuntivo.", de="Ich bitte Sie, mir bald zu antworten."),
       A("Welcher Gruß ist am formellsten?", ["Atentamente,", "Un abrazo,", "Besos,"], 0, "Atentamente = mit freundlichen Grüßen."),
       A("Wie beginnt man, wenn man den Namen nicht kennt?", ["Estimados señores:", "Hola amigos:"], 0, "formell."),
       U("Ich danke Ihnen im Voraus.", ["Le agradezco de antemano.", "Muchas gracias de antemano."], "de antemano.")],
      typische_fehler=["*Estimado señor Pérez,* mit Komma – im Spanischen: **Doppelpunkt**.", "Mitten in der Mail zu *tú* wechseln – formell durchgehend **usted**."]),
]

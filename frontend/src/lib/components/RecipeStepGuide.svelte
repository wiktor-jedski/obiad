<script module lang="ts">
  import type { Component } from "svelte";

  type SceneRange = readonly [
    lastStep: number,
    load: () => Promise<{
      default: Component<{ step: number; progress: number }>;
    }>,
  ];

  // Alternate catalogs can assign the same meal ID to a different recipe.
  const scenes: Record<string, readonly SceneRange[]> = {
    "https://www.themealdb.com/meal/53241": [
      [16, () => import("./VietnameseVegParcels.svelte")],
    ],
    "https://www.themealdb.com/meal/53244": [
      [18, () => import("./PrawnNoodleSaladWithCrispyShallots.svelte")],
    ],
    "https://www.themealdb.com/meal/53245": [
      [13, () => import("./NoodleBowlSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53246": [
      [11, () => import("./TangyCarrotCabbageOnionSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53247": [
      [16, () => import("./SeaBassWithSizzledGingerChilliSpringOnions.svelte")],
    ],
    "https://www.themealdb.com/meal/53251": [
      [24, () => import("./TurkishLahmacun.svelte")],
    ],
    "https://www.themealdb.com/meal/53483": [
      [21, () => import("./AcarajeBlackEyedPeaFrittersWithShrimpFilling.svelte")],
    ],
    "https://www.themealdb.com/meal/53230": [
      [11, () => import("./PurpleSproutingBroccoliTempuraWithNuocCham.svelte")],
    ],
    "https://www.themealdb.com/meal/53232": [
      [16, () => import("./VietnameseChickenSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53233": [
      [13, () => import("./SaltPepperSquid.svelte")],
    ],
    "https://www.themealdb.com/meal/53234": [
      [12, () => import("./SalmonNoodleSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/53235": [
      [11, () => import("./VietnameseStyleCaramelPork.svelte")],
    ],
    "https://www.themealdb.com/meal/53236": [
      [13, () => import("./VietnameseStyleVeggieHotpot.svelte")],
    ],
    "https://www.themealdb.com/meal/53237": [
      [26, () => import("./VietnamesePorkSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53238": [
      [19, () => import("./BeefPho.svelte")],
    ],
    "https://www.themealdb.com/meal/52828": [
      [14, () => import("./VietnameseGrilledPorkBunThitNuong.svelte")],
    ],
    "https://www.themealdb.com/meal/52997": [
      [23, () => import("./BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumber.svelte")],
    ],
    "https://www.themealdb.com/meal/53227": [
      [25, () => import("./RicePaperDumplings.svelte")],
    ],
    "https://www.themealdb.com/meal/53228": [
      [11, () => import("./VietnameseCaramelTrout.svelte")],
    ],
    "https://www.themealdb.com/meal/53229": [
      [19, () => import("./SteakVietnameseNoodleSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53326": [
      [21, () => import("./VenezuelanSancocho.svelte")],
    ],
    "https://www.themealdb.com/meal/53327": [
      [13, () => import("./VenezuelanCoconutChicken.svelte")],
    ],
    "https://www.themealdb.com/meal/53328": [
      [19, () => import("./VenezuelanShreddedBeef.svelte")],
    ],
    "https://www.themealdb.com/meal/52817": [
      [13, () => import("./StovetopEggplantWithHarissaChickpeasAndCuminYogurt.svelte")],
    ],
    "https://www.themealdb.com/meal/52818": [
      [12, () => import("./ChickenFajitaMacAndCheese.svelte")],
    ],
    "https://www.themealdb.com/meal/52848": [
      [10, () => import("./BeanSausageHotpot.svelte")],
    ],
    "https://www.themealdb.com/meal/52863": [
      [13, () => import("./VegetarianCasserole.svelte")],
    ],
    "https://www.themealdb.com/meal/52864": [
      [34, () => import("./MushroomChestnutRotolo.svelte")],
    ],
    "https://www.themealdb.com/meal/52867": [
      [7, () => import("./VegetarianChilli.svelte")],
    ],
    "https://www.themealdb.com/meal/52873": [
      [22, () => import("./BeefDumplingStew.svelte")],
    ],
    "https://www.themealdb.com/meal/52996": [
      [20, () => import("./FrenchOnionChickenWithRoastedCarrotsMashedPotatoes.svelte")],
    ],
    "https://www.themealdb.com/meal/52784": [
      [21, () => import("./SmokyLentilChiliWithSquash.svelte")],
    ],
    "https://www.themealdb.com/meal/52841": [
      [14, () => import("./CreamyTomatoSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/52842": [
      [14, () => import("./BroccoliStiltonSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/52975": [
      [18, () => import("./TunaAndEggBriks.svelte")],
    ],
    "https://www.themealdb.com/meal/53078": [
      [6, () => import("./BeetrootSoupBorscht.svelte")],
    ],
    "https://www.themealdb.com/meal/53312": [
      [9, () => import("./TangyCabbageSlaw.svelte")],
    ],
    "https://www.themealdb.com/meal/53313": [
      [18, () => import("./BeetrootLatkes.svelte")],
    ],
    "https://www.themealdb.com/meal/53315": [
      [11, () => import("./RosemaryBraisedRedCabbageWithKabanos.svelte")],
    ],
    "https://www.themealdb.com/meal/52971": [
      [25, () => import("./Kafteji.svelte")],
    ],
    "https://www.themealdb.com/meal/52972": [
      [9, () => import("./TunisianLambSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/52973": [
      [14, () => import("./LeblebiSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/52974": [
      [14, () => import("./KeleyaZaara.svelte")],
    ],
    "https://www.themealdb.com/meal/53211": [
      [18, () => import("./LemongrassBeefStewWithNoodles.svelte")],
    ],
    "https://www.themealdb.com/meal/53212": [
      [13, () => import("./ThaiDrumsticks.svelte")],
    ],
    "https://www.themealdb.com/meal/53213": [
      [11, () => import("./ThaiStyleFishBrothWithGreens.svelte")],
    ],
    "https://www.themealdb.com/meal/53214": [
      [15, () => import("./ThaiGreenChickenSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/53198": [
      [11, () => import("./ThaiFriedRiceWithPrawnsPeas.svelte")],
    ],
    "https://www.themealdb.com/meal/53199": [
      [8, () => import("./ThaiBeefStirFry.svelte")],
    ],
    "https://www.themealdb.com/meal/53201": [
      [14, () => import("./StirFriedChickenWithChilliesBasil.svelte")],
    ],
    "https://www.themealdb.com/meal/53203": [
      [24, () => import("./ThaiRiceNoodleSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53205": [
      [9, () => import("./ThaiPrawnCurry.svelte")],
    ],
    "https://www.themealdb.com/meal/53207": [
      [17, () => import("./TomKhaGai.svelte")],
    ],
    "https://www.themealdb.com/meal/53208": [
      [12, () => import("./ThaiCoconutVegBroth.svelte")],
    ],
    "https://www.themealdb.com/meal/53210": [
      [19, () => import("./ThaiPumpkinSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/52774": [
      [9, () => import("./PadSeeEw.svelte")],
    ],
    "https://www.themealdb.com/meal/52814": [
      [20, () => import("./ThaiGreenCurry.svelte")],
    ],
    "https://www.themealdb.com/meal/52827": [
      [18, () => import("./MassamanBeefCurry.svelte")],
    ],
    "https://www.themealdb.com/meal/53192": [
      [22, () => import("./PanangChickenCurryKaengPanangGai.svelte")],
    ],
    "https://www.themealdb.com/meal/53193": [
      [13, () => import("./DrunkenNoodlesPadKeeMao.svelte")],
    ],
    "https://www.themealdb.com/meal/53194": [
      [19, () => import("./TomYumSoupWithPrawns.svelte")],
    ],
    "https://www.themealdb.com/meal/53195": [
      [11, () => import("./ThaiCurryNoodleSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/53197": [
      [16, () => import("./ThaiPorkPeanutCurry.svelte")],
    ],
    "https://www.themealdb.com/meal/53092": [
      [6, () => import("./FasoliyyehBiZZaytSyrianGreenBeansWithOliveOil.svelte")],
    ],
    "https://www.themealdb.com/meal/53094": [
      [16, () => import("./BabaGhanoush.svelte")],
    ],
    "https://www.themealdb.com/meal/53173": [
      [7, () => import("./QuickGazpacho.svelte")],
    ],
    "https://www.themealdb.com/meal/53175": [
      [22, () => import("./SpanishStyleSlowCookedLambShoulderBeans.svelte")],
    ],
    "https://www.themealdb.com/meal/53180": [
      [7, () => import("./GarlickyPrawnsWithSherry.svelte")],
    ],
    "https://www.themealdb.com/meal/53181": [
      [16, () => import("./SpanishBeansWithChickenChorizo.svelte")],
    ],
    "https://www.themealdb.com/meal/53184": [
      [11, () => import("./SpanishRicePrawnOnePot.svelte")],
    ],
    "https://www.themealdb.com/meal/53186": [
      [15, () => import("./ChickenWithSaffronRaisinsPineNuts.svelte")],
    ],
    "https://www.themealdb.com/meal/53039": [
      [12, () => import("./PiriPiriChickenAndSlaw.svelte")],
    ],
    "https://www.themealdb.com/meal/53081": [
      [16, () => import("./PotatoSaladOlivierSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53142": [
      [13, () => import("./SpicedTortilla.svelte")],
    ],
    "https://www.themealdb.com/meal/53144": [
      [9, () => import("./GambasAlAjillo.svelte")],
    ],
    "https://www.themealdb.com/meal/53147": [
      [13, () => import("./ArrozConGambasYCalamar.svelte")],
    ],
    "https://www.themealdb.com/meal/53157": [
      [17, () => import("./ChorizoSoftBoiledEggSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53166": [
      [11, () => import("./ChickpeaChorizoSpinachStew.svelte")],
    ],
    "https://www.themealdb.com/meal/53172": [
      [14, () => import("./PatatasBravas.svelte")],
    ],
    "https://www.themealdb.com/meal/52979": [
      [19, () => import("./BitterballenDutchMeatballs.svelte")],
    ],
    "https://www.themealdb.com/meal/53071": [
      [23, () => import("./BeefAsado.svelte")],
    ],
    "https://www.themealdb.com/meal/52769": [
      [11, () => import("./Kapsalon.svelte")],
    ],
    "https://www.themealdb.com/meal/52869": [
      [13, () => import("./TahiniLentils.svelte")],
    ],
    "https://www.themealdb.com/meal/52981": [
      [19, () => import("./SnertDutchSplitPeaSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/53047": [
      [14, () => import("./MoroccanCarrotSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/53073": [
      [17, () => import("./EggplantAdobo.svelte")],
    ],
    "https://www.themealdb.com/meal/53075": [
      [8, () => import("./TortangTalong.svelte")],
    ],
    "https://www.themealdb.com/meal/52765": [
      [13, () => import("./ChickenEnchiladaCasserole.svelte")],
    ],
    "https://www.themealdb.com/meal/52782": [
      [25, () => import("./LambTomatoAndSweetSpices.svelte")],
    ],
    "https://www.themealdb.com/meal/52826": [
      [15, () => import("./BraisedBeefChilli.svelte")],
    ],
    "https://www.themealdb.com/meal/52843": [
      [21, () => import("./LambTagine.svelte")],
    ],
    "https://www.themealdb.com/meal/52870": [
      [19, () => import("./ChickpeaFajitas.svelte")],
    ],
    "https://www.themealdb.com/meal/53050": [
      [21, () => import("./AyamPercik.svelte")],
    ],
    "https://www.themealdb.com/meal/53051": [
      [26, () => import("./NasiLemak.svelte")],
    ],
    "https://www.themealdb.com/meal/53053": [
      [19, () => import("./BeefRendang.svelte")],
    ],
    "https://www.themealdb.com/meal/52831": [
      [12, () => import("./ChickenKaraage.svelte")],
    ],
    "https://www.themealdb.com/meal/52871": [
      [12, () => import("./YakiUdon.svelte")],
    ],
    "https://www.themealdb.com/meal/53033": [
      [8, () => import("./JapaneseGohanRice.svelte")],
    ],
    "https://www.themealdb.com/meal/53034": [
      [13, () => import("./JapaneseKatsudon.svelte")],
    ],
    "https://www.themealdb.com/meal/53048": [
      [18, () => import("./MeeGorengMamak.svelte")],
    ],
    "https://www.themealdb.com/meal/53112": [
      [19, () => import("./KenyanBeefCurry.svelte")],
    ],
    "https://www.themealdb.com/meal/53113": [
      [10, () => import("./SukumaWiki.svelte")],
    ],
    "https://www.themealdb.com/meal/53350": [
      [12, () => import("./CornedBeefAndCabbageJamaicanStyle.svelte")],
    ],
    "https://www.themealdb.com/meal/52811": [
      [23, () => import("./Ribollita.svelte")],
    ],
    "https://www.themealdb.com/meal/52823": [
      [14, () => import("./SalmonPrawnRisotto.svelte")],
    ],
    "https://www.themealdb.com/meal/52835": [
      [12, () => import("./FettucineAlfredo.svelte")],
    ],
    "https://www.themealdb.com/meal/52839": [
      [17, () => import("./ChilliPrawnLinguine.svelte")],
    ],
    "https://www.themealdb.com/meal/52844": [
      [25, () => import("./Lasagne.svelte")],
    ],
    "https://www.themealdb.com/meal/52866": [
      [14, () => import("./SquashLinguine.svelte")],
    ],
    "https://www.themealdb.com/meal/52941": [
      [21, () => import("./RedPeasSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/53345": [
      [15, () => import("./JamaicanCurryChickenRecipe.svelte")],
    ],
    "https://www.themealdb.com/meal/52775": [
      [15, () => import("./VeganLasagna.svelte")],
    ],
    "https://www.themealdb.com/meal/52777": [
      [16, () => import("./MediterraneanPastaSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/52783": [
      [29, () => import("./RigatoniWithFennelSausageSauce.svelte")],
    ],
    "https://www.themealdb.com/meal/52807": [
      [23, () => import("./BainganBharta.svelte")],
    ],
    "https://www.themealdb.com/meal/52808": [
      [18, () => import("./LambRoganJosh.svelte")],
    ],
    "https://www.themealdb.com/meal/52865": [
      [18, () => import("./MatarPaneer.svelte")],
    ],
    "https://www.themealdb.com/meal/52964": [
      [24, () => import("./SmokedHaddockKedgeree.svelte")],
    ],
    "https://www.themealdb.com/meal/53358": [
      [21, () => import("./ChickenMandi.svelte")],
    ],
    "https://www.themealdb.com/meal/52785": [
      [14, () => import("./DalFry.svelte")],
    ],
    "https://www.themealdb.com/meal/52795": [
      [17, () => import("./ChickenHandi.svelte")],
    ],
    "https://www.themealdb.com/meal/52805": [
      [24, () => import("./LambBiryani.svelte")],
    ],
    "https://www.themealdb.com/meal/52806": [
      [17, () => import("./TandooriChicken.svelte")],
    ],
    "https://www.themealdb.com/meal/53006": [
      [16, () => import("./Moussaka.svelte")],
    ],
    "https://www.themealdb.com/meal/53008": [
      [21, () => import("./StuffedLambTomatoes.svelte")],
    ],
    "https://www.themealdb.com/meal/53009": [
      [17, () => import("./LambAndLemonSouvlaki.svelte")],
    ],
    "https://www.themealdb.com/meal/53011": [
      [16, () => import("./ChickenQuinoaGreekSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/52764": [
      [14, () => import("./GaridesSaganaki.svelte")],
    ],
    "https://www.themealdb.com/meal/52911": [
      [15, () => import("./SummerPistou.svelte")],
    ],
    "https://www.themealdb.com/meal/52918": [
      [27, () => import("./FishStewWithRouille.svelte")],
    ],
    "https://www.themealdb.com/meal/52919": [
      [13, () => import("./FennelDauphinoise.svelte")],
    ],
    "https://www.themealdb.com/meal/52920": [
      [12, () => import("./ChickenMarengo.svelte")],
    ],
    "https://www.themealdb.com/meal/52921": [
      [30, () => import("./ProvencalOmeletteCake.svelte")],
    ],
    "https://www.themealdb.com/meal/52922": [
      [19, () => import("./PrawnFennelBisque.svelte")],
    ],
    "https://www.themealdb.com/meal/52935": [
      [21, () => import("./SteakDiane.svelte")],
    ],
    "https://www.themealdb.com/meal/52832": [
      [26, () => import("./CoqAuVin.svelte")],
    ],
    "https://www.themealdb.com/meal/52903": [
      [14, () => import("./FrenchOnionSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/53027": [
      [22, () => import("./Koshari.svelte")],
    ],
    "https://www.themealdb.com/meal/53028": [
      [16, () => import("./Shawarma.svelte")],
    ],
    "https://www.themealdb.com/meal/53057": [
      [19, () => import("./TraditionalCroatianGoulash.svelte")],
    ],
    "https://www.themealdb.com/meal/53058": [
      [12, () => import("./CroatianBeanStew.svelte")],
    ],
    "https://www.themealdb.com/meal/53557": [
      [11, () => import("./ExtraCrispyChickenWings.svelte")],
    ],
    "https://www.themealdb.com/meal/53574": [
      [25, () => import("./QuarkAndRhubarbPie.svelte")],
    ],
    "https://www.themealdb.com/meal/53074": [
      [12, () => import("./GrilledEggplantWithCoconutMilk.svelte")],
    ],
    "https://www.themealdb.com/meal/53079": [
      [17, () => import("./FishSoupUkha.svelte")],
    ],
    "https://www.themealdb.com/meal/53083": [
      [19, () => import("./LambPilafPlov.svelte")],
    ],
    "https://www.themealdb.com/meal/53045": [
      [26, () => import("./PortugueseFishStewCaldeiradaDePeixe.svelte")],
    ],
    "https://www.themealdb.com/meal/53068": [
      [18, () => import("./BeefMechado.svelte")],
    ],
    "https://www.themealdb.com/meal/53070": [
      [17, () => import("./BeefCaldereta.svelte")],
    ],
    "https://www.themealdb.com/meal/53077": [
      [17, () => import("./CabbageSoupShchi.svelte")],
    ],
    "https://www.themealdb.com/meal/53126": [
      [19, () => import("./BrunLapskausNorwegianBeefVegetableStew.svelte")],
    ],
    "https://www.themealdb.com/meal/52772": [
      [17, () => import("./TeriyakiChickenCasserole.svelte")],
    ],
    "https://www.themealdb.com/meal/52821": [
      [14, () => import("./LaksaKingPrawnNoodles.svelte")],
    ],
    "https://www.themealdb.com/meal/52940": [
      [14, () => import("./BrownStewChicken.svelte")],
    ],
    "https://www.themealdb.com/meal/53032": [
      [15, () => import("./TonkatsuPork.svelte")],
    ],
    "https://www.themealdb.com/meal/53065": [
      [28, () => import("./Sushi.svelte")],
    ],
    "https://www.themealdb.com/meal/53349": [
      [11, () => import("./JamaicanPepperShrimp.svelte")],
    ],
    "https://www.themealdb.com/meal/53364": [
      [11, () => import("./JamaicanSteamedCabbage.svelte")],
    ],
    "https://www.themealdb.com/meal/53388": [
      [21, () => import("./RunnerBeanMashSnijbonenStamppot.svelte")],
    ],
    "https://www.themealdb.com/meal/52771": [
      [11, () => import("./SpicyArrabiataPenne.svelte")],
    ],
    "https://www.themealdb.com/meal/52781": [
      [23, () => import("./IrishStew.svelte")],
    ],
    "https://www.themealdb.com/meal/52837": [
      [15, () => import("./PilchardPuttanesca.svelte")],
    ],
    "https://www.themealdb.com/meal/52838": [
      [20, () => import("./VenetianDuckRagu.svelte")],
    ],
    "https://www.themealdb.com/meal/52851": [
      [13, () => import("./NuttyChickenCurry.svelte")],
    ],
    "https://www.themealdb.com/meal/52868": [
      [12, () => import("./KidneyBeanCurry.svelte")],
    ],
    "https://www.themealdb.com/meal/52938": [
      [27, () => import("./JamaicanBeefPatties.svelte")],
    ],
    "https://www.themealdb.com/meal/53359": [
      [22, () => import("./BeefMandi.svelte")],
    ],
    "https://www.themealdb.com/meal/52847": [
      [20, () => import("./PorkCassoulet.svelte")],
    ],
    "https://www.themealdb.com/meal/52852": [
      [17, () => import("./TunaNicoise.svelte")],
    ],
    "https://www.themealdb.com/meal/52879": [
      [22, () => import("./ChickenParmentier.svelte")],
    ],
    "https://www.themealdb.com/meal/52904": [
      [29, () => import("./BeefBourguignon.svelte")],
    ],
    "https://www.themealdb.com/meal/52906": [
      [26, () => import("./Flamiche.svelte")],
    ],
    "https://www.themealdb.com/meal/52934": [
      [20, () => import("./ChickenBasquaise.svelte")],
    ],
    "https://www.themealdb.com/meal/53012": [
      [22, () => import("./GigantesPlaki.svelte")],
    ],
    "https://www.themealdb.com/meal/53549": [
      [16, () => import("./ChickenSaladWithMushroomsAndBacon.svelte")],
    ],
    "https://www.themealdb.com/meal/53055": [
      [10, () => import("./CevapiSausages.svelte")],
    ],
    "https://www.themealdb.com/meal/53378": [
      [8, () => import("./SesameCucumberSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53531": [
      [13, () => import("./ChickenInOrangeSauceRecipePolloALaNaranja.svelte")],
    ],
    "https://www.themealdb.com/meal/53532": [
      [16, () => import("./CreamyCornSoupRecipe.svelte")],
    ],
    "https://www.themealdb.com/meal/53534": [
      [14, () => import("./PapasChorreadasRecipePotatoesWithCreamAndCheeseSauce.svelte")],
    ],
    "https://www.themealdb.com/meal/53536": [
      [10, () => import("./BlackBeansHotpot.svelte")],
    ],
    "https://www.themealdb.com/meal/53538": [
      [5, () => import("./MangoTropicalSalsa.svelte")],
    ],
    "https://www.themealdb.com/meal/53540": [
      [10, () => import("./PolloEnSalsa.svelte")],
    ],
    "https://www.themealdb.com/meal/52945": [
      [14, () => import("./KungPaoChicken.svelte")],
    ],
    "https://www.themealdb.com/meal/52946": [
      [14, () => import("./KungPoPrawns.svelte")],
    ],
    "https://www.themealdb.com/meal/52950": [
      [13, () => import("./SzechuanBeef.svelte")],
    ],
    "https://www.themealdb.com/meal/53366": [
      [16, () => import("./BeefAndBroccoliStirFry.svelte")],
    ],
    "https://www.themealdb.com/meal/53367": [
      [22, () => import("./ChickenFriedRice.svelte")],
    ],
    "https://www.themealdb.com/meal/53372": [
      [12, () => import("./ChineseTomatoEggStirFry.svelte")],
    ],
    "https://www.themealdb.com/meal/53374": [
      [16, () => import("./SichuanEggplant.svelte")],
    ],
    "https://www.themealdb.com/meal/53376": [
      [19, () => import("./SweetAndSourChicken.svelte")],
    ],
    "https://www.themealdb.com/meal/52804": [
      [8, () => import("./Poutine.svelte")],
    ],
    "https://www.themealdb.com/meal/53336": [
      [13, () => import("./MolassesBakedBeans.svelte")],
    ],
    "https://www.themealdb.com/meal/53488": [
      [13, () => import("./CabbageWithGroundBeef.svelte")],
    ],
    "https://www.themealdb.com/meal/53489": [
      [27, () => import("./PotatoMoussakaRecipe.svelte")],
    ],
    "https://www.themealdb.com/meal/53490": [
      [7, () => import("./CottageCheeseAndFetaStuffedPeppers.svelte")],
    ],
    "https://www.themealdb.com/meal/53492": [
      [9, () => import("./BulgarianGreenSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53498": [
      [19, () => import("./SamlarKariKhmerRedCurry.svelte")],
    ],
    "https://www.themealdb.com/meal/53521": [
      [13, () => import("./PorotosGranadosChileanBeanStew.svelte")],
    ],
    "https://www.themealdb.com/meal/53469": [
      [18, () => import("./BeefPumpkinStew.svelte")],
    ],
    "https://www.themealdb.com/meal/53470": [
      [14, () => import("./Seswaa.svelte")],
    ],
    "https://www.themealdb.com/meal/53473": [
      [7, () => import("./CurriedSpinachFromBotswana.svelte")],
    ],
    "https://www.themealdb.com/meal/53478": [
      [12, () => import("./GrilledCornWithGarlicMayoGratedCheese.svelte")],
    ],
    "https://www.themealdb.com/meal/53481": [
      [13, () => import("./BahiaStyleMoquecaPrawnStew.svelte")],
    ],
    "https://www.themealdb.com/meal/53484": [
      [9, () => import("./SimpleHeartOfPalmTomatoSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53486": [
      [15, () => import("./EasyWhiteBeanSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/53487": [
      [12, () => import("./OysterMushroomSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/53444": [
      [17, () => import("./TiroleanDumplings.svelte")],
    ],
    "https://www.themealdb.com/meal/53445": [
      [13, () => import("./KaspressknodelCheeseDumplings.svelte")],
    ],
    "https://www.themealdb.com/meal/53453": [
      [12, () => import("./BengaliChickenCurryWithPotatoes.svelte")],
    ],
    "https://www.themealdb.com/meal/53461": [
      [14, () => import("./MacaroniPie.svelte")],
    ],
    "https://www.themealdb.com/meal/53463": [
      [18, () => import("./BelgianMeatballsInLiegeSyrupSauce.svelte")],
    ],
    "https://www.themealdb.com/meal/53464": [
      [19, () => import("./FlemishHutsepot.svelte")],
    ],
    "https://www.themealdb.com/meal/53467": [
      [20, () => import("./LiegeoiseSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53468": [
      [19, () => import("./BelgianStoemp.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/138-omlet-z-szynka-warzywami": [
      [11, () => import("./OmeletWithHamAndVegetables.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/148-zapiekanka-makaronowa-z-szynka": [
      [13, () => import("./PastaCasseroleWithHam.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/154-frykadelki-w-sosie-pomidorowym-z-mozzarella": [
      [16, () => import("./MeatballsInTomatoSauceWithMozzarella.svelte")],
    ],
    "https://www.themealdb.com/meal/53106": [
      [19, () => import("./WarmRoastAsparagusSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53134": [
      [19, () => import("./Empanadas.svelte")],
    ],
    "https://www.themealdb.com/meal/53139": [
      [8, () => import("./Faina.svelte")],
    ],
    "https://www.themealdb.com/meal/53141": [
      [10, () => import("./CarbonadaCriolla.svelte")],
    ],
    "https://www.themealdb.com/meal/53433": [
      [8, () => import("./MangoChow.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/159-tortilla-z-kurczakiem": [
      [13, () => import("./ChickenTortilla.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/206-risotto-z-kurczakiem": [
      [18, () => import("./RisottoWithChicken.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/215-tortellini-z-brokulem": [
      [16, () => import("./TortelliniWithBroccoli.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/223-filety-z-kurczaka-zapiekane-z-krakersami": [
      [13, () => import("./BakedChickenBreastsWithCrackers.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/224-kotlety-ziemniaczano-kalafiorowo-brokulowe": [
      [18, () => import("./PotatoCauliflowerAndBroccoliCutlets.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/227-makaron-z-miesem-brokulem-w-sosie-pieczarkowym": [
      [18, () => import("./PastaWithPorkAndBroccoliInMushroomSauce.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/255-kurczak-w-ziolach": [
      [20, () => import("./ChickenWithHerbs.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/332-marchewkowe-pancakes": [
      [11, () => import("./CarrotPancakes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/338-chili-con-carne": [
      [15, () => import("./ChiliConCarne.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/358-makaron-z-truskawkami": [
      [9, () => import("./PastaWithStrawberries.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/362-pieczone-udka-z-kurczaka-z-ziemniakami": [
      [16, () => import("./BakedChickenDrumsticksWithPotatoes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/364-gulasz-z-serc-drobiowych": [
      [15, () => import("./PoultryHeartGoulash.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/368-bigos": [
      [24, () => import("./Bigos.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/375-piers-z-kaczki-z-sosem-wisniowym": [
      [18, () => import("./DuckBreastWithCherrySauce.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/385-bezglutenowe-nalesniki-kukurydziane": [
      [8, () => import("./GlutenFreeCornPancakes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/420-biala-kielbasa-z-cebula-i-piwem": [
      [10, () => import("./BakedWhiteSausageWithOnionAndBeer.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/421-biala-kielbasa-z-kiszona-kapusta": [
      [18, () => import("./BakedWhiteSausageWithSauerkraut.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/425-makaron-z-serem-na-slodko": [
      [7, () => import("./SweetPastaWithTwarog.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/428-watrobka-z-ciecierzyca": [
      [11, () => import("./ChickenLiverWithChickpeas.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/435-kurczak-po-chinsku-z-orzeszkami-ziemnymi": [
      [13, () => import("./ChickenInChineseStyleWithPeanuts.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/437-bezglutenowe-nalesniki-gryczane": [
      [9, () => import("./GlutenFreeBuckwheatPancakes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/447-cannelloni-z-dynia-pod-beszamelem": [
      [25, () => import("./CannelloniWithPumpkinAndBechamel.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/451-pierogi-z-kapusta-i-grzybami": [
      [33, () => import("./PierogiWithSauerkrautAndMushrooms.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/468-makaron-z-bobem": [
      [17, () => import("./PastaWithFavaBeans.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/231-burek-z-serem": [
      [24, () => import("./CheeseBurek.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/471-leczo-z-cukinii": [
      [18, () => import("./ZucchiniLecso.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/500-nalesniki-szpinakowe": [
      [11, () => import("./SpinachPancakes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/503-zupa-krem-z-brokulow-dieta-dr-dabrowskiej": [
      [15, () => import("./BroccoliCreamSoup.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/504-papryka-nadziewana-szpinakiem-dieta-dr-dabrowskiej": [
      [20, () => import("./StuffedPepperWithSpinach.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/518-placki-z-cukinii-niskoweglowodanowe": [
      [13, () => import("./LowCarbZucchiniPancakes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/520-curry-z-cukinii-ciecierzycy-pieczarek": [
      [15, () => import("./CurryWithZucchiniChickpeasAndMushrooms.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/532-pieczona-dorada": [
      [9, () => import("./BakedGiltheadBream.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/128-placki-ziemniaczano-marchewkowe": [
      [15, () => import("./PotatoAndCarrotPancakes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/251-gyros-z-makaronem-warzywami": [
      [16, () => import("./GyrosWithPastaAndVegetables.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/552-ryba-po-grecku": [
      [21, () => import("./FishInGreekStyle.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/555-kotlety-z-serka-wiejskiego": [
      [8, () => import("./CottageCheeseCutlets.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/567-biala-kielbasa-pieczona-z-cebula-jablkami": [
      [12, () => import("./BakedWhiteSausageWithOnionAndApples.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/605-ryz-curry-z-kurczakiem": [
      [18, () => import("./CurryRiceWithChicken.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/646-krokiety-z-miesem": [
      [35, () => import("./MeatCroquettes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/650-lazanki-z-kiszona-kapusta-kielbasa": [
      [22, () => import("./LazankiWithSauerkrautAndSausage.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/242-kotlety-schabowe-w-sosie-smietanowo-musztardowym": [
      [24, () => import("./PorkChopsInMustardCreamSauce.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/319-zapiekanka-ziemniaczana": [
      [14, () => import("./PotatoCasserole.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/328-zapiekanka-z-kapusty-miesa-mielonego": [
      [15, () => import("./CabbageAndMincedMeatCasserole.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/653-makaron-z-miesem-mielonym-szpinakiem": [
      [17, () => import("./PastaWithMincedMeatAndSpinach.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/654-keto-nalesniki-bez-maki": [
      [8, () => import("./KetoPancakesWithoutFlour.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/655-papryki-faszerowane-miesem-mielonym-cukinia": [
      [20, () => import("./StuffedPeppersWithMincedMeatAndZucchini.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/657-ryz-z-miesem-mielonym-brokulem": [
      [19, () => import("./RiceWithMincedMeatAndBroccoli.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/658-pieczona-dynia-z-feta": [
      [19, () => import("./RoastedPumpkinWithFeta.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Radish_Pie": [
      [22, () => import("./RadishPie.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Spaghetti_alla_Puttanesca": [
      [15, () => import("./SpaghettiAllaPuttanesca.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Tarbes_Salad": [
      [13, () => import("./TarbesSalad.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/333-gulasz-paprykowo-smietanowy": [
      [23, () => import("./PaprikaCreamPorkStew.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/659-boeuf-stroganow": [
      [23, () => import("./BeefStroganoff.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/661-gulasz-wolowy": [
      [20, () => import("./BeefStew.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/662-zeberka-pieczone-z-cebula": [
      [13, () => import("./RoastedPorkRibsWithOnion.svelte")],
    ],
    "https://www.themealdb.com/meal/53482": [
      [17, () => import("./BlackBeanMeatStewFeijoada.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Cabbage_Kimchi": [
      [17, () => import("./CabbageKimchi.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Aj%C3%AD_de_Gallina_(Peruvian_Chili_Chicken)": [
      [17, () => import("./AjiDeGallina.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Ossobuco_Alla_Milanese": [
      [20, () => import("./Ossobuco.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Pattaya_Fried_Rice": [
      [16, () => import("./PattayaFriedRice.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Hamburger": [
      [7, () => import("./Hamburger.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Chicken_Tikka_Masala": [
      [11, () => import("./ChickenTikkaMasala.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Fresh_Mozzarella_Bruschetta": [
      [11, () => import("./MozzarellaBruschetta.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:French_Toast": [
      [7, () => import("./FrenchToast.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Paella_de_Marisco": [
      [22, () => import("./SeafoodPaella.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Pork_Gyoza": [
      [11, () => import("./PorkGyoza.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Rice_and_Lentils_(Mejadra)": [
      [13, () => import("./Mejadra.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Risotto_(Basic)": [
      [15, () => import("./Risotto.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Spaghetti_alla_Carbonara": [
      [12, () => import("./Carbonara.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/131-golabki-z-miesem-ryzem": [
      [13, () => import("./CabbageRolls.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/186-placki-z-cukinii": [
      [25, () => import("./ZucchiniPancakes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/228-flammkuchen-tarte-flambee": [
      [10, () => import("./Flammkuchen.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/285-nalesniki-z-ciecierzycy": [
      [8, () => import("./ChickpeaPancakes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/469-frittata-z-bobem": [
      [14, () => import("./FavaFrittata.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/470-ratatouille": [
      [18, () => import("./Ratatouille.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/481-pierogi-ruskie": [
      [21, () => import("./PierogiRuskie.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/562-szakszuka-shakshuka": [
      [21, () => import("./Shakshuka.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/595-krokiety-z-pieczarkami-jajkiem-zoltym-serem": [
      [21, () => import("./MushroomCroquettes.svelte")],
    ],
    "https://www.themealdb.com/meal/52773": [
      [7, () => import("./TeriyakiSalmon.svelte")],
    ],
    "https://www.themealdb.com/meal/52780": [
      [15, () => import("./ChickenGratin.svelte")],
    ],
    "https://www.themealdb.com/meal/52797": [
      [12, () => import("./PotatoSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/52803": [
      [22, () => import("./BeefWellington.svelte")],
    ],
    "https://www.themealdb.com/meal/52820": [
      [22, () => import("./KatsuChicken.svelte")],
    ],
    "https://www.themealdb.com/meal/52850": [
      [13, () => import("./ChickenCouscous.svelte")],
    ],
    "https://www.themealdb.com/meal/52955": [
      [11, () => import("./EggDropSoup.svelte")],
    ],
    "https://www.themealdb.com/meal/53059": [
      [3, () => import("./SoupPrep.svelte")],
      [10, () => import("./SoupPot.svelte")],
      [17, () => import("./SoupFinish.svelte")],
    ],
    "https://www.themealdb.com/meal/53067": [
      [20, () => import("./StuffedPeppers.svelte")],
    ],
    "https://www.themealdb.com/meal/53076": [
      [7, () => import("./BreadOmelette.svelte")],
    ],
    "https://www.themealdb.com/meal/53091": [
      [12, () => import("./FalafelPita.svelte")],
    ],
    "https://www.themealdb.com/meal/53160": [
      [13, () => import("./PistoVegetables.svelte")],
      [18, () => import("./PistoEggs.svelte")],
    ],
    "https://www.themealdb.com/meal/53191": [
      [15, () => import("./PadThai.svelte")],
    ],
    "https://www.themealdb.com/meal/53202": [
      [11, () => import("./ThaiSteamedFish.svelte")],
    ],
    "https://www.themealdb.com/meal/53204": [
      [10, () => import("./CurryKebabs.svelte")],
    ],
    "https://www.themealdb.com/meal/53240": [
      [10, () => import("./TofuStirFry.svelte")],
    ],
    "https://www.themealdb.com/meal/53248": [
      [14, () => import("./SalmonAndNoodleParcels.svelte")],
    ],
    "https://www.themealdb.com/meal/53491": [
      [8, () => import("./ShopskaSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/53502": [
      [13, () => import("./KhmerBanhXeo.svelte")],
    ],
  };
</script>

<script lang="ts">
  import type { Messages } from "../i18n";
  import type { MealRecipe } from "../recipes";
  import RecipeAnimation from "./RecipeAnimation.svelte";

  let { recipe, dictionary }: { recipe: MealRecipe; dictionary: Messages } =
    $props();
  const steps = $derived(recipe.steps);
  let index = $state(0);
  let viewer: HTMLDivElement;
  const step = $derived(index + 1);
  const loadScene = $derived(
    scenes[recipe.source]?.find(([last]) => step <= last)?.[1],
  );
  const sceneModule = $derived(loadScene?.());

  function fromList(next: number) {
    index = next;
    viewer.scrollIntoView({ block: "start", behavior: "instant" });
    viewer.focus({ preventScroll: true });
  }
</script>

<div class="mx-auto max-w-3xl">
  <div
    bind:this={viewer}
    tabindex="-1"
    role="group"
    aria-label={dictionary.stepPosition(step, steps.length)}
    class="scroll-mt-3 outline-none"
  >
    <p class="mb-3 text-center text-xl font-semibold">
      {index + 1}/{steps.length}
    </p>
    <figure>
      <div
        class="relative isolate rounded-xl border-2 border-dark-secondary/60 bg-[#303236] text-dark-text-primary"
      >
        <div
          class="mx-auto flex min-h-44 max-w-2xl items-center justify-center px-10 py-3 text-center sm:min-h-64"
        >
          {#if sceneModule}
            {#await sceneModule then { default: Scene }}
              {#key step}<RecipeAnimation {Scene} {step} {dictionary} />{/key}
            {:catch}
              <span>{dictionary.animationUnavailable()}</span>
            {/await}
          {:else}
            <span>{dictionary.animationUnavailable()}</span>
          {/if}
        </div>
        {#if index > 0}
          <button
            type="button"
            aria-label={dictionary.previousStep()}
            onclick={() => index--}
            class="absolute top-1/2 left-0.5 size-10 -translate-y-1/2 cursor-pointer rounded-full text-2xl font-bold hover:bg-white/10"
            >‹</button
          >
        {/if}
        {#if step < steps.length}
          <button
            type="button"
            aria-label={dictionary.nextStep()}
            onclick={() => index++}
            class="absolute top-1/2 right-0.5 size-10 -translate-y-1/2 cursor-pointer rounded-full text-2xl font-bold hover:bg-white/10"
            >›</button
          >
        {/if}
      </div>
      <figcaption
        aria-live="polite"
        class="mx-auto mt-3 max-w-prose text-center text-lg font-semibold"
      >
        {steps[index]}
      </figcaption>
    </figure>
  </div>
  <ol class="mt-6 border-t border-dark-secondary/30">
    {#each steps as text, i}
      <li class="border-b border-dark-secondary/20">
        <button
          type="button"
          aria-current={i === index ? "step" : undefined}
          onclick={() => fromList(i)}
          class="flex min-h-11 w-full cursor-pointer items-baseline gap-3 rounded-sm border-l-2 px-3 py-2 text-left hover:bg-dark-surface {i ===
          index
            ? 'border-dark-primary bg-dark-surface font-bold text-dark-primary'
            : 'border-transparent'}"
        >
          <span aria-hidden="true" class="min-w-[2ch] text-right">{i + 1}</span
          >{text}
        </button>
      </li>
    {/each}
  </ol>
</div>

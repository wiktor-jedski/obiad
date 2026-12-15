"""Cod under grated roots, leek and mustard-tomato sauce."""

from functools import partial

from operations.cod_fry import coat_or_fry
from operations.cod_prep import cut, dry, season, thaw
from operations.cod_service import arrange, chill, reheat
from operations.crisp_onion import slice_onion
from operations.grate_roots import grate_roots
from operations.leek_roots import peel, rounds, wash
from operations.root_relish import cook, onions
from recipes.step import Step

STEPS = {
    1: Step(thaw, ((8,'Wire grid*'),(28,'Glazed stoneware'),(59,'Glass shelf'),(105,'Cod loin*')),
            half_frames=True),
    2: Step(wash, ((12,'Running water'),(38,'Unwashed parsley root'),(52,'Unwashed celeriac'),
                   (87,'Leek layer*')), half_frames=True),
    3: Step(peel, ((11,'Peeler blade'),(62,'Vegetable peel*'),(85,'Onion skin*'),
                   (105,'Peeled onion')), half_frames=True),
    4: Step(partial(slice_onion, strips=True), ((1,'Sweet onion*'),(28,'Blade'),(52,'Edge'),
                                                (105,'Sweet onion*')), half_frames=True),
    5: Step(grate_roots, ((9,'Root feed'),(36,'Root feed.001'),(64,'Root feed.002'),
                          (105,'Coarse shreds*')), half_frames=True),
    6: Step(rounds, ((6,'Blade'),(48,'Edge'),(73,'Allium*'),(105,'Leek ring*')), half_frames=True),
    7: Step(onions, ((14,'Oil stream'),(36,'Onion strip*'),(90,'Turner blade'),(105,'Onion strip*')), half_frames=True),
    8: Step(partial(cook,stage=8), ((13,'Heat indicator'),(28,'Coarse shreds*'),(62,'Allium*'),
                                    (82,'Turner blade')), half_frames=True),
    9: Step(partial(cook,stage=9), ((6,'Heat indicator'),(35,'Water jet'),(72,'Bay blade*'),
                                    (98,'Allspice berry*')), half_frames=True),
    10: Step(partial(cook,stage=10), ((6,'Sugar'),(32,'Tomato paste stream'),(46,'Fine salt'),
                                      (70,'Mustard'),(95,'Turner blade')), half_frames=True),
    11: Step(partial(cook,stage=11), ((21,'Turner blade'),(54,'Water jet'),(87,'Turner blade.001'),
                                      (105,'Coarse shreds*')), half_frames=True),
    12: Step(partial(cook,stage=12), ((15,'Sample cup'),(42,'Tasting sample'),(73,'Lemon rind'),
                                      (84,'Lemon juice*')), half_frames=True),
    13: Step(partial(cook,stage=13), ((21,'Olive oil stream'),(51,'Turner blade'),(90,'Peppercorn*')),
             half_frames=True),
    14: Step(dry, ((1,'Moisture*'),(22,'Paper towel*'),(60,'Paper towel*'),(105,'Cod loin*')),
             half_frames=True),
    15: Step(cut, ((10,'Blade'),(30,'Edge'),(77,'Blade'),(105,'Cod loin*')), half_frames=True),
    16: Step(season, ((22,'Salt jar'),(58,'Pepper jar'),(85,'Salt chip*'),(105,'Pepper flake*')),
             half_frames=True),
    17: Step(coat_or_fry, ((1,'Flour bed'),(15,'Paddle*'),(28,'Cod loin*'),(85,'Cod loin*')),
             half_frames=True),
    18: Step(partial(coat_or_fry,frying=True), ((1,'Hot oil'),(21,'Paddle*'),(68,'Cod loin*'),
                                               (105,'Cod loin*')), half_frames=True),
    19: Step(arrange, ((9,'Paddle*'),(37,'Cod loin*'),(51,'Sauce cup'),(59,'Relish stream'),
                       (90,'Relish stream.001'),(105,'Tomato relish*')), half_frames=True),
    20: Step(chill, ((1,'Rising steam*'),(26,'Tomato relish*'),(49,'Lid knob'),
                     (99,'Enamel dish')), half_frames=True),
    21: Step(reheat, ((1,'Lid knob'),(27,'Enamel dish'),(48,'Door handle'),(105,'Tomato relish*')),
             half_frames=True),
}

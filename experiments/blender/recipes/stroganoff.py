"""Beef Stroganoff: quick-seared tenderloin, mushrooms and pickled cucumber."""

from functools import partial

from operations.clarified_butter import heat_ghee
from operations.cream_skillet import fold_in, gentle_heat
from operations.cut import half_moons, mushrooms
from operations.drain_pickles import drain_and_slice
from operations.fillet_prep import cut_strips, dry_beef, take_out, trim
from operations.finish_strips import season_and_serve
from operations.pan_drippings import pour_juices, season_beef
from operations.saute_slices import (
    cover_skillet,
    deglaze,
    fry_mushrooms,
    fry_paste,
    paprika,
    sweat_slices,
)
from operations.skimmer_batches import first_batch, repeat_batches
from recipes.preparations import PEEL_TWO_ONIONS
from recipes.step import Step

STEPS = {
    1: Step(take_out, (
        (1, 'Glass shelf*'), (52, 'Tenderloin'), (83, 'Dipping tray walls'), (105, 'Tenderloin'),
    )),
    2: Step(dry_beef, (
        (1, 'Tenderloin'), (18, 'Paper towel*'), (47, 'Paper towel*'), (105, 'Tenderloin'),
    )),
    3: Step(trim, (
        (1, 'Fat seam'), (36, 'Blade'), (52, 'Edge'), (105, 'Fat seam'),
    )),
    4: Step(cut_strips, (
        (1, 'Beef strip*'), (37, 'Blade'), (61, 'Edge'), (105, 'Beef strip*'),
    )),
    5: PEEL_TWO_ONIONS,
    6: Step(partial(half_moons, count=9), (
        (10, 'Blade'), (52, 'Edge'), (73, 'Walnut handle'), (105, 'Sweet onion*'),
    ), half_frames=True),
    7: Step(mushrooms, (
        (32, 'Blade'), (32, 'Edge'), (32, 'Walnut handle'), (52, 'Chestnut cap.002'),
    )),
    8: Step(drain_and_slice, (
        (1, 'Pickling brine'), (18, 'Draining brine*'), (43, 'Blade'), (75, 'Edge'), (105, 'Pickle stick*'),
    ), half_frames=True),
    9: Step(partial(heat_ghee, with_oil=True), (
        (21, 'Oil stream'), (53, 'Heat indicator'), (68, 'Clarified butter'), (105, 'Butter pool'),
    ), half_frames=True),
    10: Step(first_batch, (
        (1, 'Beef strip*'), (36, 'Beef strip*'), (65, 'Sizzle*'), (80, 'Turner blade'), (105, 'Beef strip*'),
    ), half_frames=True),
    11: Step(repeat_batches, (
        (7, 'Draining rib*'), (15, 'Beef strip*'), (29, 'Beef strip*'), (55, 'Skimmer rim'),
        (105, 'Beef strip*'),
    ), half_frames=True),
    12: Step(pour_juices, (
        (1, 'Pan juices'), (38, 'Juice stream'), (61, 'Juice stream'), (105, 'Collected juices'),
    ), half_frames=True),
    13: Step(season_beef, (
        (19, 'Salt crystal*'), (48, 'Pepper jar'), (55, 'Peppercorn*'), (105, 'Glass dome'),
    ), half_frames=True),
    14: Step(heat_ghee, (
        (1, 'Browned fond*'), (17, 'Clarified butter'), (53, 'Heat indicator'), (105, 'Butter pool'),
    ), half_frames=True),
    15: Step(sweat_slices, (
        (1, 'Onion strip*'), (36, 'Onion strip*'), (77, 'Turner blade'), (105, 'Onion strip*'),
    ), half_frames=True),
    16: Step(fry_mushrooms, (
        (1, 'Pan mushroom 0 flesh'), (37, 'Pan mushroom 5 flesh'), (54, 'Mushroom juices'),
        (76, 'Turner blade'), (105, 'Pan mushroom 0 flesh'),
    ), half_frames=True),
    17: Step(paprika, (
        (8, 'Sweet paprika'), (38, 'Salt jar'), (57, 'Pepper jar'), (87, 'Turner blade'),
    ), half_frames=True),
    18: Step(fry_paste, (
        (15, 'Tomato paste'), (36, 'Tomato paste'), (75, 'Turner blade'), (105, 'Seasoned butter'),
    ), half_frames=True),
    19: Step(deglaze, (
        (15, 'Heat indicator'), (48, 'Water jet'), (75, 'Jug wall'), (105, 'Pan stock'),
    )),
    20: Step(cover_skillet, (
        (1, 'Pan stock'), (28, 'Lid collar'), (48, 'Enamel knob'), (91, 'Rising steam*'),
    )),
    21: Step(fold_in, (
        (15, 'Cream stream'), (26, 'Dijon mustard'), (39, 'Pickle stick*'),
        (61, 'Reserved juice stream'), (91, 'Turner blade'),
    ), half_frames=True),
    22: Step(gentle_heat, (
        (1, 'Beef strip*'), (40, 'Bubble*'), (69, 'Rising steam*'), (105, 'Creamy sauce'),
    )),
    23: Step(season_and_serve, (
        (18, 'Salt jar'), (43, 'Pepper jar'), (71, 'Chopped parsley*'),
        (105, 'Stroganoff sauce'), (105, 'Chopped parsley*'),
    ), half_frames=True),
}

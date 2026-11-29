# TrueShot

TrueShot is Hunter Edmonds' computer-vision project for clay shooting. The shooter follows the clay and holds an arming button. A camera tracks the clay, and the system decides when to fire.

Hunter built the first prototype in 23 days, from measuring the gun on October 25 to the first live test on November 17, 2026.

## Range results

### November 28, 2026

Only one of four recorded attempts fired. On the other three, the hammer never dropped. A follow-up change was still awaiting verification at the time of the range notes.

### November 19, 2026

**Afternoon.** Hunter counted at least five broken clays out of about 16 thrown. Power cuts left only five button presses on record, so the footage captures part of the session. One press produced two shots from a single command.

![Phone and onboard footage of the same clay breaking](docs/media/range_2026-11-19/shot_phone_and_gun_view_hit.gif)

*The same hit from two angles. The phone view is on the left, the onboard camera on the right.*

**Morning.** About 25 clays were thrown. The gun fired at roughly five and broke one. The onboard computer repeatedly lost power.

### November 17, 2026

**Two shots, two broken clays.** That was the first live test. Hunter pressed the button nine times. The system issued seven fire commands, two shots actually fired, and the printed mount broke after the second shot.

## The build

![The assembled TrueShot prototype on its first range day](docs/media/hero_assembled.jpg)

A Raspberry Pi records camera frames, motion data and decisions for each button press. Hunter can replay a session on a laptop and compare what the system recorded with what happened on the range.

The [project presentation](docs/presentation/TrueShot_presentation.pptx) follows the build from the first measurements through range testing, with footage from the shooter's phone and the onboard camera.

## Safety

This prototype was built for clay targets on a supervised range. The November 19 double fire and repeated power losses are part of its test record.

## License

Built by Hunter Edmonds. [MIT license](LICENSE).

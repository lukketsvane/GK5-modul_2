// RAUP GK5 R01 - mekaniske, straumlause prøver. IKKJE produksjonsdelar.
// Vel del i OpenSCAD Customizer og eksporter STL. Mål etter print.
// Alle mål mm. Ikkje plasser dummy saman med eit spenningssett system.
part = "slot"; // [slot,cell_cad,cell_protected,pcb_cad,pcb_adafruit,bend]
$fn=100;
module cell(d,l) { rotate([0,90,0]) cylinder(d=d,h=l); }
module slot_coupon() {
    // Frittståande sporprøve, ikkje nøyaktig kopi av chassis.
    widths=[1.2,1.4,1.6,1.8];
    difference(){
        cube([52,24,9]);
        for(i=[0:3]) translate([6+i*13-widths[i]/2,-1,3]) cube([widths[i],26,7]);
    }
    for(i=[0:3]) translate([2+i*13,7,9]) linear_extrude(0.5)
        text(str(widths[i]),size=3);
}
if(part=="slot") slot_coupon();
else if(part=="cell_cad") cell(18.4,65.2);
else if(part=="cell_protected") cell(18.6,69.1);
else if(part=="pcb_cad") cube([32.55,14,4.7]);
else if(part=="pcb_adafruit") cube([38.1,33.02,1.6]); // berre kortomriss, ikkje full komponenthøgd
else if(part=="bend") {
    // R37.2 ytre formflate, 12 mm høg prøveboge. For screening av film, ikkje faktisk diffusorform.
    difference(){
        cylinder(r=37.2,h=12);
        cylinder(r=30,h=12.1);
        translate([-38,-38,-1]) cube([76,38,14]);
    }
}

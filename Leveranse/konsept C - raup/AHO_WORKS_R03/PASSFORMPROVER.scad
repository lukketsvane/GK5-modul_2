// RAUP AHO WORKS R03 - mekaniske, straumlause prøver. IKKJE produksjonsdelar.
// Vel del i OpenSCAD Customizer og eksporter STL. Mål etter print.
// Alle mål mm. Ikkje plasser dummy saman med eit spenningssett system.
part = "slot"; // [slot,cell_cad,cell_protected,cell_protected_max,pcb_cad,pcb_adafruit,bend,foot_coupon,led_coupon,foot_sj5302,cell_qr,cell_qr_max]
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
else if(part=="cell_protected_max") cell(18.8,69.3); // øvre nominelle toleranse, kontaktrom kjem i tillegg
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

else if(part=="foot_coupon") {
    // Nominell lomme og SJ5312-omriss, IKKJE ferdig fotfeste.
    difference(){ cube([40,24,5]); translate([10,12,4.4]) cylinder(d=10.4,h=0.7); translate([29,12,4.4]) cylinder(d=12.7,h=0.7); }
}
else if(part=="led_coupon") {
    // 95.407 mm spor, verifiser fysisk stripe og kabelmargin før bruk.
    difference(){ cube([107.407,12,5.5]); translate([6,1.9,4.6]) cube([95.407,8.2,1]); }
}

else if(part=="foot_sj5302") {
    diameters=[8.1,8.3,8.5];
    difference(){ cube([42,20,5]); for(i=[0:2]) translate([8+i*13,10,4.4]) cylinder(d=diameters[i],h=.7); }
}
else if(part=="cell_qr") cell(18.7,69.2);
else if(part=="cell_qr_max") cell(18.9,69.4);

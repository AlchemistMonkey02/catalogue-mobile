import os
import csv

OUT_DIR_ROOT = r"c:\Users\DELL\Desktop\catlouge builder\sample_sheets"
OUT_DIR_CLIENT = r"c:\Users\DELL\Desktop\catlouge builder\ecommerce-product-catalog-main\client\public\sample_sheets"

os.makedirs(OUT_DIR_ROOT, exist_ok=True)
os.makedirs(OUT_DIR_CLIENT, exist_ok=True)

PROD_HEADERS = [
    "Product_Name", "SKU", "Category", "Price", "MRP", "Unit", 
    "Size", "Thickness_Or_Grade", "Finish", "Material", "Application", "Stock", 
    "Image_URL", "Short_Description"
]

DATABANK_HEADERS = [
    "Category Section", "Specification / Item Title", "Short Tag (Button)", 
    "Selling Rate (₹)", "MRP (₹)", "Price Range", "Sub-Group / Type", "Detailed Description & Marketing Notes"
]

# ==============================================================================
# 1. GARLIC SPECIALTY (5 SHEETS)
# ==============================================================================

garlic_sheet1 = [
    ["Malwa Sun-Cured Desi White Garlic (Export A+ Jumbo)", "GRL-EXP-01", "Garlic Specialty", "220", "280", "kg", "50 - 65 mm (Grade A+ Large)", "Grade A+ Jumbo", "Sun-Cured Export Clean White Skin", "100% Organically Grown Malwa Garlic", "International Export & Commercial Food Processing", "1200", "/assets/garlic/garlic-01.jpeg", "Signature export caliber with tightly bound cloves and high bioactive allicin."],
    ["Super Exhibition Jumbo Malwa Garlic (>65mm)", "GRL-EXP-02", "Garlic Specialty", "260", "330", "kg", ">65 mm Extra Jumbo", "Special Exhibition Jumbo", "Intact Solar-Cured Papery White Sheath", "Mineral-Rich Malwa Basalt Soil Cultivar", "Selective Middle East & European Consignments", "650", "/assets/garlic/garlic-02.jpeg", "Rare extra-jumbo caliber bulbs sorted specifically for premium international markets."],
    ["Single Clove Desi Himalayan / Malwa Pearl (Ek-Pothi)", "GRL-EXP-03", "Garlic Specialty", "580", "750", "kg", "20 - 30 mm (Single Clove)", "Pearl Medicinal Grade", "Natural Pinkish-White Clove Sheath", "High-Bioactive Allicin Therapeutic Cultivar", "Ayurvedic Health Tonics & Premium Gourmet Culinary", "350", "/assets/garlic/garlic-03.jpeg", "Traditional unparted single clove garlic treasured for maximum medicinal allicin purity."],
    ["Clean Hand-Stemmed Export Consignment Garlic (55-65mm)", "GRL-EXP-04", "Garlic Specialty", "235", "300", "kg", "55 - 65 mm Calibrated", "Export Consignment Grade", "Machine-Trimmed Roots & Uniform Stem Cut", "Export Certified Solar-Dried White Garlic", "Bulk Sea-Freight & Reefer Container Shipments", "2500", "/assets/garlic/garlic-04.jpeg", "Cleanly dressed bulb lot with verified moisture under 64% for long ocean transit."],
    ["Malwa Desi Bold Clove Selected Bulbs (Grade A+)", "GRL-EXP-05", "Garlic Specialty", "240", "310", "kg", "50 - 60 mm Bold", "Grade A+ Bold Clove", "Natural Snow-White Triple Outer Wrap", "100% Desi Variety (High Essential Oils)", "Supermarket Master Cartons & Horeca Export", "1800", "/assets/garlic/garlic-05.jpeg", "Heavy, firm bulbs packed with pungent cloves ideal for export lookbooks."]
]

garlic_sheet2 = [
    ["Medium Cured Malwa Table Garlic (Grade A Medium)", "GRL-MND-01", "Garlic Specialty", "180", "230", "kg", "40 - 50 mm (Grade A Medium)", "Grade A Commercial", "Sun-Cured Intact Skin", "High Allicin Standard Desi Variety", "Daily Retail Packs, Hotel Chains & General Kitchen Use", "850", "/assets/garlic/garlic-02.jpeg", "Standard culinary table garlic sorted from auction lots."],
    ["Baran Mandi Sorted Desi Table Garlic Lot (Grade A)", "GRL-MND-02", "Garlic Specialty", "175", "225", "kg", "42 - 50 mm Standard", "Grade A Mandi Lot", "Naturally Sun-Dried White Skin", "Organically Cured Desi Crop", "Wholesale Mandi Auctions & Regional Distribution", "4200", "/assets/garlic/garlic-06.jpeg", "Auction-tested Mandi lots packed in aerated mesh bags."],
    ["Rajasthan Desi Table Garlic Bold Medium (45-52mm)", "GRL-MND-03", "Garlic Specialty", "190", "245", "kg", "45 - 52 mm Selected", "Bold Table Medium", "Clean Stem-Dressed Natural Skin", "Black Soil High-Aroma Cultivar", "Regional Supermarket Chains & Food Caterers", "1600", "/assets/garlic/garlic-07.jpeg", "Cleanly graded medium bulbs balanced for both home culinary and bulk retail."],
    ["Pratapgarh Mandi Certified White Table Bulbs", "GRL-MND-04", "Garlic Specialty", "185", "235", "kg", "40 - 48 mm Medium", "Mandi Certified Grade", "Traditional Solar-Cured Firm Cloves", "Authentic Malwa Desi Seedline", "State Mandi Wholesale Consignments & Supply Chains", "3100", "/assets/garlic/garlic-08.jpeg", "Highly aromatic firm table garlic harvested across Southern Rajasthan plateaus."],
    ["Wholesale Semi-Cleaned Desi Garlic Sacks (Grade A-)", "GRL-MND-05", "Garlic Specialty", "165", "210", "kg", "38 - 48 mm Commercial", "Commercial Table Wholesale", "Natural Farm Finish with Protective Husk", "Standard Farm Harvest Desi Garlic", "Wholesale Kirana Stores & Bulk Food Markets", "5000", "/assets/garlic/garlic-09.jpeg", "Cost-effective wholesale sacks for distributors looking for fresh daily stock."]
]

garlic_sheet3 = [
    ["Processing Caliber Malwa Garlic (Small/Goli Bulbs)", "GRL-PRC-01", "Garlic Specialty", "140", "180", "kg", "30 - 40 mm (Grade B Small)", "Grade B Processing", "Natural Firm Outer Skin", "100% Organically Grown Malwa Cultivar", "Commercial Garlic Paste, Puree & Pickle Manufacturing", "2400", "/assets/garlic/garlic-03.jpeg", "Economy processing caliber with high juice and pungent oil yield."],
    ["Dehydration Grade Extra-Small Garlic (25-35mm Goli)", "GRL-PRC-02", "Garlic Specialty", "125", "160", "kg", "25 - 35 mm Dehydration", "Dehydration Grade Goli", "Dry Thin Outer Husk", "High Dry-Matter Low Moisture Bulbs", "Industrial Garlic Flakes, Granules & Powder Dehydration", "6000", "/assets/garlic/garlic-10.jpeg", "High dry matter content bulbs specifically suited for hot-air dehydration plants."],
    ["Industrial Puree & Extract Bulk Garlic Stock", "GRL-PRC-03", "Garlic Specialty", "135", "175", "kg", "28 - 38 mm Processing", "Industrial Puree Grade", "Machine-Graded Sound Bulbs", "Pungent Bioactive Desi Seedline", "Ready-to-Cook Paste Brands & Sauce Manufacturers", "3800", "/assets/garlic/garlic-11.jpeg", "Graded sound bulbs providing high allicin release during industrial wet milling."],
    ["Seasoning Mix & Masala Mill Garlic Caliber (Grade B)", "GRL-PRC-04", "Garlic Specialty", "130", "170", "kg", "30 - 38 mm Mill Caliber", "Milling Grade Caliber", "Crisp Solar-Dried Bulb Sheaths", "Traditional Malwa Farm Harvest", "Dry Spice Blenders, Namkeen Seasoning & Curry Masala", "4500", "/assets/garlic/garlic-12.jpeg", "Uniform small bulbs suited for industrial peeling rollers and spice mills."],
    ["High-Solids Pickling Caliber Desi Garlic Lot", "GRL-PRC-05", "Garlic Specialty", "145", "185", "kg", "32 - 40 mm Pickling Caliber", "Pickling Caliber Selected", "Tight Clove Sheath Farm Finish", "Mineral-Rich Basalt Grown Garlic", "Traditional Oil & Vinegar Pickles, Chutneys & Brines", "2900", "/assets/garlic/garlic-13.jpeg", "Firm cloves that retain crunch and natural pungency throughout pickling fermentation."]
]

garlic_sheet4 = [
    ["Fresh Peeled Whole Garlic Cloves (Vacuum Nitrogen Pack)", "GRL-RTL-01", "Garlic Specialty", "320", "420", "kg", "Standard Peeled Cloves", "Peeled Ready-to-Use", "100% Skinless Clean Clove Surface", "HACCP Certified Washed & Nitrogen Packed", "Cloud Kitchens, Fine Dining & QSR Convenience", "500", "/assets/garlic/garlic-01.jpeg", "Machine-peeled fresh whole cloves packaged in food-grade vacuum pouches."],
    ["Retail Consumer Net Mesh Bags (500g Pre-Pack)", "GRL-RTL-02", "Garlic Specialty", "110", "145", "pack", "500g Pre-Pack (45-55mm)", "Retail Consumer Pack", "Aerated Ventilated Red Netting", "Export Grade A Clean White Bulbs", "Supermarket Produce Aisles & Modern Trade Retail", "1200", "/assets/garlic/garlic-05.jpeg", "Convenient half-kilogram retail consumer mesh packs ready for supermarket displays."],
    ["Traditional Hand-Braided Desi Garlic Ropes (1 kg)", "GRL-RTL-03", "Garlic Specialty", "280", "360", "piece", "1 kg Hanging Braid", "Artisanal Hanging Braid", "Naturally Air-Drying Braided Stem", "Authentic Heritage Farm Desi Bulbs", "Organic Grocers, Gourmet Pantries & Kitchen Displays", "300", "/assets/garlic/garlic-04.jpeg", "Traditional braided garlic hanging strings that naturally preserve freshness for months."],
    ["Gourmet Minced Fresh Garlic in Olive Oil (250g Jar)", "GRL-RTL-04", "Garlic Specialty", "195", "250", "jar", "250g Glass Jar", "Gourmet Value-Added", "Coarsely Minced Fresh Desi Cloves", "Extra Virgin Oil Infused Malwa Garlic", "Boutique Delis, Continental Kitchens & Pizza Toppings", "800", "/assets/garlic/garlic-02.jpeg", "Ready-to-use aromatic minced garlic preserved in premium olive oil without artificial preservatives."],
    ["Sun-Dried Crispy Garlic Flakes (500g Pouch)", "GRL-RTL-05", "Garlic Specialty", "340", "440", "pack", "500g Zip Pouch", "Dehydrated Premium Flakes", "Crisp Golden Dehydrated Slices", "100% Pure Desi Garlic (No Additives)", "Instant Noodles, Soups, Garnishing & Global Pantries", "950", "/assets/garlic/garlic-03.jpeg", "Crisp, golden-white garlic flakes rehydrating in seconds to deliver full fresh flavor."]
]

garlic_sheet5 = [
    ["Rate Preset", "50 - 65 mm (Grade A+ Large Bulbs)", "50-65mm A+", "220", "280", "₹200 – ₹260 / kg", "Grading Preset", "Primary export-grade bulb caliber with large uniform cloves"],
    ["Rate Preset", "40 - 50 mm (Grade A Medium Bulbs)", "40-50mm A", "180", "230", "₹160 – ₹210 / kg", "Grading Preset", "Standard commercial grade for retail packs and culinary use"],
    ["Rate Preset", "30 - 40 mm (Grade B Small Bulbs)", "30-40mm B", "140", "180", "₹120 – ₹160 / kg", "Grading Preset", "Economy processing caliber ideal for paste, flake, and powder dehydration"],
    ["Rate Preset", "Special Large Bulb (> 65 mm Extra Jumbo)", ">65mm Jumbo", "260", "330", "₹240 – ₹310 / kg", "Grading Preset", "Ultra-premium exhibition jumbo grade for selective export consignments"],
    ["Rate Preset", "Single Clove Medicinal Garlic (Ek-Pothi)", "Ek-Pothi 1x", "580", "750", "₹520 – ₹680 / kg", "Grading Preset", "Single unparted bulb prized for maximum allicin concentration"],
    ["Size", "50 - 65 mm (Grade A+ Large)", "50-65mm A+", "", "", "", "Sizing", "Bulb caliper 50-65 mm"],
    ["Size", "40 - 50 mm (Grade A Medium)", "40-50mm A", "", "", "", "Sizing", "Bulb caliper 40-50 mm"],
    ["Size", "30 - 40 mm (Grade B Goli/Small)", "30-40mm B", "", "", "", "Sizing", "Bulb caliper 30-40 mm"],
    ["Size", "Special Extra Jumbo (> 65 mm)", ">65mm Jumbo", "", "", "", "Sizing", "Bulb caliper > 65 mm"],
    ["Size", "Single Clove Pearl (20 - 30 mm)", "20-30mm Pearl", "", "", "", "Sizing", "Bulb caliper 20-30 mm"],
    ["Finish", "Sun-Cured Export Clean White Skin", "Sun-Cured White", "", "", "", "Finish", "100% naturally solar-cured with intact outer protective sheath"],
    ["Finish", "Natural Pinkish-White Clove Skin", "Pinkish-White", "", "", "", "Finish", "High bioactive pigment with traditional farm finish"],
    ["Finish", "Fully Root-Trimmed & Stem-Dressed", "Stem-Dressed", "", "", "", "Finish", "Machine-dressed with clean-cut roots and uniform stem trimming"],
    ["Finish", "Peeled Whole Cloves (Vacuum Nitrogen Pack)", "Peeled Clean", "", "", "", "Finish", "Skinless whole cloves packed with zero preservatives"],
    ["Finish", "Aerated Red Mesh Packaging Finish", "Mesh Pack", "", "", "", "Finish", "Breathable export mesh bags allowing continuous airflow"],
    ["Material", "100% Organically Grown Malwa Garlic", "Organically Grown", "", "", "", "Cultivar", "Organically cultivated in high-mineral black basalt soil"],
    ["Material", "Moisture < 65%, High Natural Allicin Content", "Moisture <65%", "", "", "", "Agro Standard", "Laboratory verified moisture content below 65% for long transit life"],
    ["Material", "Desi Traditional Variety (Heavy Pungency)", "Desi Traditional", "", "", "", "Cultivar", "Pure indigenous seedline with concentrated essential oils"],
    ["Material", "Heavy Dry-Matter Content (> 35% Solids)", "Solids >35%", "", "", "", "Agro Standard", "Optimized solids content yielding higher recovery during dehydration"],
    ["Material", "GAP & HACCP Export Certified Farm Lot", "GAP Certified", "", "", "", "Certification", "Certified agricultural practices adhering to global food safety norms"],
    ["Application", "Commercial Culinary & Food Processing", "Culinary & Processing", "", "", "", "Application", "Ideal for hotels, packaged foods, and seasoning mixes"],
    ["Application", "Bulk Mandi Wholesale & Export Consignments", "Export Wholesale", "", "", "", "Application", "Sea-freight and reefer container export certified"],
    ["Application", "Industrial Garlic Paste, Puree & Extract", "Industrial Puree", "", "", "", "Application", "High wet-mill recovery for ready-to-cook food brands"],
    ["Application", "Hot-Air Garlic Flake & Powder Dehydration", "Dehydration Flakes", "", "", "", "Application", "Dense dry matter producing bright white dehydrated flakes"],
    ["Application", "Supermarket Modern Trade Retail Packs", "Retail Consumer", "", "", "", "Application", "Barcode-ready consumer net bags for grocery chains"],
    ["Heading", "Malwa Sun-Cured Pure Desi White Garlic", "", "", "", "", "Cover / Title", "Signature hero title for catalogue covers"],
    ["Heading", "Export Grade Bulb Caliber & Mandi Sorting", "", "", "", "", "Section Title", "Section headline for sorting standards"],
    ["Heading", "From Mineral-Rich Black Basalt Soil to Global Tables", "", "", "", "", "Cover / Title", "Narrative cover title emphasizing geographic origin"],
    ["Heading", "Certified High-Allicin Pungency for Gourmet Excellence", "", "", "", "", "Section Title", "Feature headline for culinary buyers"],
    ["Heading", "Commercial Processing Calibers & Industrial Supply", "", "", "", "", "Section Title", "B2B headline for bulk paste and dehydration buyers"],
    ["Tagline", "High-Allicin Pungency • Farm-Fresh Solar Cured • Export Certified", "", "", "", "", "Tagline", "Catalogue banner tagline"],
    ["Tagline", "Pure Malwa Desi Harvest • Unmatched Bioactive Pungency", "", "", "", "", "Tagline", "Authentic heritage brand catchphrase"],
    ["Tagline", "Uniform Caliber Sorting • Long Sea-Transit Shelf Life", "", "", "", "", "Tagline", "Export-oriented logistics catchphrase"],
    ["Tagline", "Farm Direct • Clean Root Trimmed • 100% Solar Dried", "", "", "", "", "Tagline", "Clean farm packaging tagline"],
    ["Tagline", "The Benchmark of Authentic Desi Garlic Quality", "", "", "", "", "Tagline", "Brand excellence closing catchphrase"],
    ["Story", "Malwa Black Basalt Soil & Bioactive Allicin", "", "", "", "", "Harvest Story", "Our garlic is harvested across the mineral-rich Malwa plateau, cured under direct sun to preserve its high bioactive allicin concentration."],
    ["Story", "Generational Solar-Curing Traditions of Baran", "", "", "", "", "Harvest Story", "Farmers across Baran have perfected natural solar curing for decades, preserving papery outer wrappers that safeguard fresh clove firmness."],
    ["Story", "Zero-Chemical Post-Harvest Handling", "", "", "", "", "Harvest Story", "Every bulb is dried under natural dry winds and sunlight without artificial bleaching, yielding wholesome bulbs with full aromatic oils."],
    ["Story", "Precision Mechanical Sorting & Grading Standards", "", "", "", "", "Harvest Story", "Our sorting plant uses electronic caliber sizing to ensure that every export crate contains identical bulb calibers down to the millimeter."],
    ["Story", "Sustainable Cold-Chain & Aerated Logistics", "", "", "", "", "Harvest Story", "Packed in high-tensile aerated mesh sacks, our garlic maintains uninterrupted air circulation from farm gate to international destination ports."],
    ["Highlight", "Certified high natural allicin concentration (> 4.5 mg/g) delivering unmatched therapeutic pungency", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Solar cured under direct sun with tight protective sheaths for verified transit shelf life of 90+ days", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Strict laboratory verified moisture content under 64% preventing fungal growth and sprout emergence", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Caliber calibrated sorting with clean-trimmed roots and uniform stems ready for immediate retail display", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "100% traceable to organic contract farm clusters in the fertile black basalt belt of Rajasthan", "", "", "", "", "Feature Highlight", "Key selling bullet point"]
]

# ==============================================================================
# 2. KOTA STONE SPECIALTY (5 SHEETS)
# ==============================================================================

kotastone_sheet1 = [
    ["Mirror Polished Blue Kota Stone Tiles (600x600 mm)", "KST-POL-01", "Kota Stone Specialty", "42", "55", "sq.ft", "600x600 mm (22mm Calibrated)", "20-22mm Calibrated", "Factory Mirror Polished (High Gloss)", "Fine-Grained Calcite Limestone", "High-Traffic Commercial Flooring & Hospital Corridors", "15000", "/assets/kota-stone/blue-kota-stone-1.jpg", "Premium blue limestone polished to high luster, ultra-durable and non-porous."],
    ["Mirror Polished Blue Kota Jumbo Slabs (1200x600 mm)", "KST-POL-02", "Kota Stone Specialty", "52", "68", "sq.ft", "1200x600 mm (25mm Calibrated)", "24-26mm Calibrated", "Italian Multi-Head Mirror Polished", "Selected Premium Blue Limestone", "Luxury Hotel Lobbies, Auditoriums & Banquet Halls", "8500", "/assets/kota-stone/blue-kota-stone-2.jpg", "Large format mirror polished slabs with seamless joint finish."],
    ["Polished Blue Kota Skirting & Riser Strips (150x600 mm)", "KST-POL-03", "Kota Stone Specialty", "38", "50", "sq.ft", "150x600 mm (18mm Machine-Cut)", "18mm Calibrated", "Pre-Polished Chamfered Top Edge", "High Density Natural Blue Limestone", "Staircase Risers, Wall Skirting & Edge Borders", "6000", "/assets/kota-stone/blue-kota-stone-3.jpg", "Ready-to-install pre-polished skirting with bullnosed edge option."],
    ["Mirror Polished Blue Kota Step Treads (300x1200 mm)", "KST-POL-04", "Kota Stone Specialty", "58", "75", "sq.ft", "300x1200 mm (30mm Heavy-Duty)", "30mm Solid Tread", "Polished Surface with Anti-Slip Grooves", "Quarry Selected Dense Limestone", "Commercial Staircase Treads & Metro Railway Stations", "4200", "/assets/kota-stone/blue-kota-stone-4.jpg", "Heavy gauge solid step treads featuring pre-cut safety anti-slip grooves."],
    ["Diamond Gangsaw Polished Blue Slabs (Custom Cut)", "KST-POL-05", "Kota Stone Specialty", "48", "62", "sq.ft", "600x900 mm (22mm Sawn)", "22mm Sawn Calibrated", "Diamond Line Polished Silk Finish", "Natural Deep Blue Quarry Stratum", "Corporate Offices, Universities & Educational Campuses", "9500", "/assets/kota-stone/Blue-Kota-Stone-Tiles-1.jpg", "Consistent color tone with zero pinholes, ideal for heavy footfall zones."]
]

kotastone_sheet2 = [
    ["Honed Satin Velvet Green Kota Stone (600x600 mm)", "KST-HON-01", "Kota Stone Specialty", "36", "48", "sq.ft", "600x600 mm (20mm Calibrated)", "18-20mm Calibrated", "Honed Matte / Satin Velvet Finish", "Natural Green-Grey Calcite Limestone", "School Corridors, Laboratories & Residential Floors", "12000", "/assets/kota-stone/blue-kota-stone-2.jpg", "Silky smooth matte finish offering pleasant barefoot feel without glare."],
    ["Leather Finish Green Kota Architectural Tiles", "KST-HON-02", "Kota Stone Specialty", "45", "60", "sq.ft", "600x600 mm (22mm Antique)", "22mm Calibrated", "River-Washed Antique Leather Finish", "Dense Natural Green Kota Bed", "Spa Centers, Verandahs & Heritage Villa Living Rooms", "7500", "/assets/kota-stone/blue-kota-stone-3.jpg", "Textured leather finish enhancing natural grain variations with slip resistance."],
    ["Honed Green Kota Calibrated Slabs (600x900 mm)", "KST-HON-03", "Kota Stone Specialty", "40", "52", "sq.ft", "600x900 mm (25mm Calibrated)", "25mm Calibrated", "Fine Honed Matte 400-Grit", "High-Carbonate Non-Porous Limestone", "Government Offices, Courthouses & Hospital Wards", "9000", "/assets/kota-stone/blue-kota-stone-1.jpg", "Chemical-resistant honed limestone suited for clean healthcare environments."],
    ["Bush-Hammered Green Kota Safety Pavers", "KST-HON-04", "Kota Stone Specialty", "44", "58", "sq.ft", "400x400 mm (30mm Heavy-Duty)", "30mm Heavy Paver", "Mechanically Bush-Hammered Texture", "Tough Compact Green Limestone", "Swimming Pool Decks, Ramps & Senior Living Walkways", "5500", "/assets/kota-stone/blue-kota-stone-4.jpg", "Evenly stippled anti-slip texture providing certified wet grip."],
    ["Shot-Blasted Satin Green Kota Wall Tiles", "KST-HON-05", "Kota Stone Specialty", "42", "56", "sq.ft", "300x600 mm (18mm Wall Tile)", "18mm Calibrated", "Fine Shot-Blasted Matte Finish", "Natural Stratified Green Limestone", "Interior Feature Walls, Cladding & Pillar Surrounds", "6800", "/assets/kota-stone/Blue-Kota-Stone-Tiles-1.jpg", "Architectural textured surface diffusing ambient light softly across interior walls."]
]

kotastone_sheet3 = [
    ["Natural Rough Split Hand-Cut Kota Pavers (400x400 mm)", "KST-RGH-01", "Kota Stone Specialty", "26", "35", "sq.ft", "400x400 mm (25-35mm Hand-Cut)", "25-35mm Natural Bed", "Natural Split Cleft Texture", "Quarry Bed Stratified Limestone", "Outdoor Driveways, Parking Lots & Garden Walkways", "20000", "/assets/kota-stone/blue-kota-stone-3.jpg", "Traditional rough hand-chiseled cleft texture naturally slip-resistant in monsoons."],
    ["Rough Hand-Cut Blue Kota Flagstones (Random Size)", "KST-RGH-02", "Kota Stone Specialty", "22", "30", "sq.ft", "Random Irregular Sizes (30-40mm)", "30-40mm Heavy Flagstone", "Rough Cleft Cleaved Surface", "Heavy Basal Limestone Bed", "Rustic Garden Patios, Farmhouse Pathways & Courtyards", "16000", "/assets/kota-stone/blue-kota-stone-4.jpg", "Organic random paving stone for landscape architects creating natural stone paths."],
    ["Tumbled Cobble-Cut Blue Kota Paving Stones (150x150 mm)", "KST-RGH-03", "Kota Stone Specialty", "48", "65", "sq.ft", "150x150 mm (50mm Heavy Cobble)", "50mm Solid Cobble", "Tumbled Rounded Edge Antique Texture", "High Compressive Limestone", "Vehicular Driveways, Heritage Streets & Plaza Paving", "4500", "/assets/kota-stone/blue-kota-stone-1.jpg", "Solid 50mm thick cobbles engineered to withstand heavy vehicular axle loads."],
    ["Rough Chiseled Edge Kota Stepping Stones (450mm Dia)", "KST-RGH-04", "Kota Stone Specialty", "180", "240", "piece", "450 mm Circular Stepping Disc", "35mm Hand-Carved Disc", "Rough Chiseled Perimeter & Natural Top", "Frost-Resistant Blue Limestone", "Lawn Pathways, Japanese Gardens & Park Landscape", "1200", "/assets/kota-stone/blue-kota-stone-2.jpg", "Charming circular stepping discs embedded directly into lawn grass."],
    ["Heavy-Duty Ramp Grooved Natural Kota Slabs", "KST-RGH-05", "Kota Stone Specialty", "34", "45", "sq.ft", "600x600 mm (30mm Calibrated)", "30mm Solid Base", "Dual Anti-Skid Cross-Hatch Chevrons", "High Wear-Resistant Blue Limestone", "Basement Parking Ramps & Industrial Loading Bays", "8000", "/assets/kota-stone/Blue-Kota-Stone-Tiles-1.jpg", "Machine-cut deep chevron grooves ensuring zero vehicle tire slippage on steep inclines."]
]

kotastone_sheet4 = [
    ["Heritage Brown Kota Stone Calibrated Tiles (600x600 mm)", "KST-BRN-01", "Kota Stone Specialty", "34", "45", "sq.ft", "600x600 mm (22mm Calibrated)", "20-22mm Calibrated", "Fine Honed Satin Finish", "Warm Earthy Brown Limestone", "Heritage Resorts, Courtyards & Dining Verandahs", "8500", "/assets/kota-stone/blue-kota-stone-4.jpg", "Warm earthy tones quarried from selective mineralized limestone seams."],
    ["Chocolate Kota Stone Honed Floor Slabs (600x900 mm)", "KST-BRN-02", "Kota Stone Specialty", "38", "50", "sq.ft", "600x900 mm (25mm Calibrated)", "25mm Calibrated", "Honed Matte Rich Chocolate Tone", "Iron-Rich Sedimentary Limestone", "Boutique Hotel Suites, Verandah Borders & Terraces", "6000", "/assets/kota-stone/blue-kota-stone-3.jpg", "Deep chocolate brown limestone contrasting beautifully alongside blue Kota borders."],
    ["Two-Tone Blue & Brown Kota Mosaic Tiles (300x300 mm)", "KST-BRN-03", "Kota Stone Specialty", "55", "72", "sq.ft", "300x300 mm Sheet (15mm Thickness)", "15mm Mesh-Mounted", "Dual Polished & Honed Geometric Pattern", "Natural Blue & Brown Kota Pieces", "Bathroom Accent Walls, Balcony Floors & Entryways", "3500", "/assets/kota-stone/blue-kota-stone-2.jpg", "Artisanal pre-mounted mosaic sheets combining cool blue and warm brown tones."],
    ["Antique Brushed Brown Kota Flagstones (400x600 mm)", "KST-BRN-04", "Kota Stone Specialty", "42", "55", "sq.ft", "400x600 mm (25mm Calibrated)", "25mm Calibrated", "Diamond Wire Brushed Rustic Texture", "Weathered Brown Limestone Stratum", "Wine Cellars, Open-Air Cafes & Farmhouse Patios", "5200", "/assets/kota-stone/blue-kota-stone-1.jpg", "Soft, weathered surface texture evoking century-old Mediterranean courtyards."],
    ["Calibrated Yellow-Brown Kota Border Strips (100x600 mm)", "KST-BRN-05", "Kota Stone Specialty", "32", "42", "sq.ft", "100x600 mm (20mm Calibrated)", "20mm Border Caliber", "Polished Edge Transition Strip", "Warm Gold-Brown Limestone", "Floor Transition Trims, Door Thresholds & Borders", "7000", "/assets/kota-stone/Blue-Kota-Stone-Tiles-1.jpg", "Decorative perimeter border strips framing main hall floor layouts."]
]

kotastone_sheet5 = [
    ["Rate Preset", "18 - 20 mm Mirror Polished Blue Slabs", "18-20mm Polish", "38", "50", "₹35 – ₹48 / sq.ft", "Thickness Preset", "Standard commercial polished grade for residential floors"],
    ["Rate Preset", "22 - 25 mm Heavy Duty Honed Blue Slabs", "22-25mm Honed", "44", "58", "₹42 – ₹56 / sq.ft", "Thickness Preset", "High-traffic institutional specification for hospitals & schools"],
    ["Rate Preset", "28 - 32 mm Calibrated Gangsaw Sawn Slabs", "28-32mm Sawn", "52", "68", "₹48 – ₹65 / sq.ft", "Thickness Preset", "Precision sawn industrial grade for factory bays & loading docks"],
    ["Rate Preset", "35 - 40 mm Natural Rough Split Hand-Cut Pavers", "35-40mm Rough", "28", "38", "₹24 – ₹36 / sq.ft", "Thickness Preset", "Traditional cleft paving stone for driveways & garden pathways"],
    ["Rate Preset", "15 mm Calibrated Export Thin Tiles", "15mm Export", "48", "62", "₹44 – ₹58 / sq.ft", "Thickness Preset", "Lightweight calibrated container-export specification"],
    ["Size", "600 x 600 mm (24x24 in)", "600x600mm", "", "", "", "Dimensions", "Standard square tile format"],
    ["Size", "600 x 900 mm (24x36 in)", "600x900mm", "", "", "", "Dimensions", "Large format rectangular slab"],
    ["Size", "600 x 1200 mm (24x48 in Jumbo)", "600x1200mm", "", "", "", "Dimensions", "Jumbo exhibition slab format"],
    ["Size", "400 x 400 mm (16x16 in Paving)", "400x400mm", "", "", "", "Dimensions", "Outdoor driveway paving format"],
    ["Size", "300 x 300 mm (12x12 in Tile)", "300x300mm", "", "", "", "Dimensions", "Compact traditional floor tile"],
    ["Finish", "Factory Mirror Polished (High Gloss)", "Mirror Polish", "", "", "", "Surface Finish", "Ultra-smooth high-reflectance finish with zero porosity"],
    ["Finish", "Honed Matte / Satin Velvet Finish", "Honed Satin", "", "", "", "Surface Finish", "Soft non-reflective satin sheen for glare-free floors"],
    ["Finish", "Natural Rough Split Cleft Texture", "Natural Split", "", "", "", "Surface Finish", "Hand-cleaved organic quarry texture with superior wet traction"],
    ["Finish", "River-Washed Antique Leather Finish", "Leather Finish", "", "", "", "Surface Finish", "Warm tactile leathered relief highlighting natural veins"],
    ["Finish", "Mechanically Bush-Hammered Anti-Slip", "Bush-Hammered", "", "", "", "Surface Finish", "Stippled non-skid surface for ramps, steps, and poolside decks"],
    ["Material", "Fine-Grained Calcite Limestone (Kota Seam)", "Calcite Limestone", "", "", "", "Rock Composition", "High-density sedimentary limestone quarried from Jhalawar-Suket belt"],
    ["Material", "Water Absorption < 0.25%, Zero Efflorescence", "Absorption <0.25%", "", "", "", "Technical Standard", "Impermeable compact rock matrix resisting stains and saline efflorescence"],
    ["Material", "Compressive Strength > 180 N/mm²", "Strength >180 N/mm²", "", "", "", "Technical Standard", "Extraordinary load bearing capacity exceeding commercial granite benchmarks"],
    ["Material", "Chemical & Acid Resistant Non-Porous Stone", "Acid Resistant", "", "", "", "Technical Standard", "Inert mineralogy suitable for chemical laboratories and healthcare units"],
    ["Material", "Cool Natural Thermal Dissipation Rock", "Thermal Dissipation", "", "", "", "Physical Standard", "Maintains cool floor temperature during scorching tropical summers"],
    ["Application", "High-Traffic Public & Institutional Flooring", "Public Flooring", "", "", "", "Application", "Ideal for airports, railway platforms, schools, and hospitals"],
    ["Application", "Industrial Chemical Flooring & Heavy Warehouses", "Industrial Flooring", "", "", "", "Application", "Immune to oil spillage, battery acids, and heavy forklift abrasion"],
    ["Application", "Exterior Driveways, Ramps & Parking Pavements", "Driveways & Ramps", "", "", "", "Application", "Heavy gauge non-skid paving resisting tire marking and weathering"],
    ["Application", "Modern Residential Living Rooms & Verandahs", "Residential Floors", "", "", "", "Application", "Dignified earthy elegance with cool barefoot thermal comfort"],
    ["Application", "Staircase Treads, Risers & Perimeter Skirting", "Staircases & Risers", "", "", "", "Application", "Solid calibrated steps with chamfered edges and anti-slip safety lines"],
    ["Heading", "Enduring Blue & Green Natural Kota Stone", "", "", "", "", "Cover / Title", "Signature hero headline for stone catalogue covers"],
    ["Heading", "Precision Sawn & Polished Limestone Specifications", "", "", "", "", "Section Title", "Section headline for calibrated stone sizing"],
    ["Heading", "Quarried from the Historic Suket Limestone Formations", "", "", "", "", "Cover / Title", "Narrative cover title emphasizing geological authenticity"],
    ["Heading", "Certified Compressive Strength for Heavy Commercial Demands", "", "", "", "", "Section Title", "Technical headline for architects and structural engineers"],
    ["Heading", "Sustainable Natural Stone Flooring Crafted for Generations", "", "", "", "", "Section Title", "Eco-friendly natural stone headline"],
    ["Tagline", "Timeless Durability • Natural Thermal Cool • Low Maintenance", "", "", "", "", "Tagline", "Catalogue cover tagline"],
    ["Tagline", "Engineered by Nature • Mined for Generations", "", "", "", "", "Tagline", "Architectural stone brand catchphrase"],
    ["Tagline", "Zero Porosity • High Compressive Strength • Stain Free", "", "", "", "", "Tagline", "Technical specification tagline"],
    ["Tagline", "Natural Comfort Underfoot for Tropical Living", "", "", "", "", "Tagline", "Residential interior catchphrase"],
    ["Tagline", "The Trusted Choice of India's Great Public Works", "", "", "", "", "Tagline", "Institutional prestige tagline"],
    ["Story", "The Historic Suket Limestone Basin Formation", "", "", "", "", "Quarry Story", "Formed hundreds of millions of years ago, Kota Stone is a compact limestone prized for extraordinary density and naturally flat bed cleavage."],
    ["Story", "Precision Diamond Gangsaw Slicing", "", "", "", "", "Quarry Story", "Our Jhalawar processing yards utilize modern multi-blade diamond gang saws to achieve consistent slab thickness with zero wave variation."],
    ["Story", "Traditional Hand-Chiseling Artisanship", "", "", "", "", "Quarry Story", "Generations of stone masons in Ramganj Mandi hand-dress flagstones with traditional chisels, creating authentic cleft edges treasured globally."],
    ["Story", "Eco-Friendly Stone with Near-Zero Carbon Footprint", "", "", "", "", "Quarry Story", "Unlike synthetic porcelain tiles baked at 1200°C, natural Kota Stone requires zero kiln firing, preserving nature while cooling interiors."],
    ["Story", "Global Architecture from Delhi to Dubai", "", "", "", "", "Quarry Story", "From India's premier government corridors to luxury resort terraces in the Middle East, Kota Stone delivers timeless dignity across climates."],
    ["Highlight", "Tested compressive strength exceeding 185 N/mm² outperforming commercial vitrified tiles", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Near-zero water absorption below 0.25% preventing dirt ingress and water stagnation", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Naturally cool thermal properties maintaining indoor floor temperature up to 6°C cooler", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Available in mirror polished, satin honed, and rustic anti-slip textured finishes", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Lifetime durability with minimal maintenance—simply repolish decades later to restore original factory gloss", "", "", "", "", "Feature Highlight", "Key selling bullet point"]
]

# ==============================================================================
# 3. SANDSTONE SPECIALTY (5 SHEETS)
# ==============================================================================

sandstone_sheet1 = [
    ["Dholpur Beige Sawn Sandstone Slabs (600x900 mm)", "SND-FAC-01", "Sandstone Specialty", "145", "195", "sq.ft", "600x900 mm (25-30mm Sawn)", "25-30mm Calibrated", "Six-Side Sawn Clean Honed Surface", "Natural Quartzite Sandstone", "Exterior Facades, High-Rise Cladding & Boundary Walls", "14000", "/assets/sand-stone/Agra-Red-Sandstone-Sandblasted.jpg", "Uniform creamy beige quartzite sandstone with refined sawn edges."],
    ["White Mint Sandstone Calibrated Tiles (600x600 mm)", "SND-FAC-02", "Sandstone Specialty", "135", "180", "sq.ft", "600x600 mm (22mm Calibrated)", "20-22mm Calibrated", "Calibrated Smooth Sawn Matte Finish", "Fine Quartz Sandstone (Mint White)", "Modern Building Elevation & Courtyard Cladding", "9500", "/assets/sand-stone/White-Mint-Sandstone.jpg", "Luminous pale mint-white sandstone reflecting sunlight gracefully."],
    ["Sandblasted Dholpur Beige Anti-Glare Panels", "SND-FAC-03", "Sandstone Specialty", "160", "215", "sq.ft", "600x1200 mm (30mm Cladding)", "30mm Solid Panel", "Fine Sandblasted Velvet Texture", "Selected Dense Dholpur Bed", "Institutional Exteriors, University Campuses & Airports", "6500", "/assets/sand-stone/slab1-600x500.jpg", "Anti-reflective sandblasted texture enhancing stone grain depth."],
    ["Grooved Linear Sandstone Rainscreen Battens", "SND-FAC-04", "Sandstone Specialty", "175", "235", "sq.ft", "150x900 mm (35mm Batten)", "35mm Mechanical Batten", "Precision Milled Linear Grooves", "High-Modulus Quartz Sandstone", "Ventilated Rainscreen Facades & Architectural Louvers", "4200", "/assets/sand-stone/Autumn-Brown-Sandstone-1024x1024.jpg", "Engineered stone battens ready for dry-cladding aluminum bracket systems."],
    ["Fluted Beige Sandstone Feature Wall Panels", "SND-FAC-05", "Sandstone Specialty", "190", "260", "sq.ft", "300x900 mm (30mm Fluted)", "30mm Fluted Profile", "CNC Machine-Fluted Scalloped Texture", "Fine-Grained Cream Sandstone", "Luxury Hotel Reception Backdrops & Entrance Portals", "3800", "/assets/sand-stone/MODAK-Sandstone-Sawn-Smooth.jpg", "Contemporary vertical fluting casting dynamic architectural shadows."]
]

sandstone_sheet2 = [
    ["Imperial Agra Red Sandstone Ashlar Walling Blocks", "SND-RED-01", "Sandstone Specialty", "165", "220", "sq.ft", "300x600 mm (50mm Heavy Ashlar)", "50mm Solid Ashlar", "Hand-Chiseled Natural Cleft Face", "Authentic Vindhyan Red Quartzite", "Heritage Monument Restoration, Fort Walls & Temples", "8500", "/assets/sand-stone/Agra-Red-Sandstone-Sandblasted.jpg", "Historic deep terra-cotta red stone used across Mughal and Rajput royal forts."],
    ["Agra Red Sandstone Calibrated Tiles (600x600 mm)", "SND-RED-02", "Sandstone Specialty", "125", "165", "sq.ft", "600x600 mm (22mm Calibrated)", "20-22mm Calibrated", "Smooth Honed Surface with Sawn Edges", "Rich Iron-Oxide Ferruginous Sandstone", "Heritage Hotel Corridors, Patios & Courtyards", "11000", "/assets/sand-stone/IMG-20151210-WA0001.jpg", "Calibrated floor tiles bringing regal imperial warmth to corridors."],
    ["Hand-Chiseled Agra Red Sandstone Kerbstones", "SND-RED-03", "Sandstone Specialty", "195", "260", "piece", "150x150x600 mm Kerb Block", "150mm Solid Kerb", "Hand-Pitched Cleft Edges", "Tough Weather-Resistant Red Stone", "Palace Driveway Edging & Heritage Pathway Borders", "2400", "/assets/sand-stone/slab1-600x500.jpg", "Rugged solid curb blocks demarcating formal estate driveways."],
    ["Agra Red Sandstone Step Treads with Bullnose", "SND-RED-04", "Sandstone Specialty", "180", "240", "sq.ft", "350x1200 mm (40mm Solid Step)", "40mm Solid Step Tread", "Honed Tread with Full Bullnosed Front", "Dense Structural Red Quartzite", "Monumental Temple Steps & Amphitheater Seating", "3200", "/assets/sand-stone/White-Mint-Sandstone.jpg", "Monolithic step treads engineered for centuries of uninterrupted exposure."],
    ["Bundi Deep Red Sandstone Rustic Cobbles (100x100 mm)", "SND-RED-05", "Sandstone Specialty", "110", "145", "sq.ft", "100x100x60 mm Solid Cobbles", "60mm Driveway Cobble", "All-Side Hand-Split Natural Cleft", "Compact Heavy Red Sandstone", "Heritage Walkways, Palace Courtyards & Stable Mews", "6500", "/assets/sand-stone/Autumn-Brown-Sandstone-1024x1024.jpg", "Centuries-tested hand-split cobbles withstanding heavy horse and vehicular traffic."]
]

sandstone_sheet3 = [
    ["Autumn Brown Sawn Patio Paving Slabs (600x900 mm)", "SND-PAT-01", "Sandstone Specialty", "120", "160", "sq.ft", "600x900 mm (22mm Calibrated)", "20-22mm Calibrated", "Natural Cleft Top with Sawn Edges", "Silica-Bonded Durable Quartz Sandstone", "Garden Patios, Outdoor Dining & Villa Terraces", "16000", "/assets/sand-stone/Autumn-Brown-Sandstone-1024x1024.jpg", "Warm variegated autumn tones with excellent weather and frost resistance."],
    ["Modak Golden Sunset Paving Slabs (600x600 mm)", "SND-PAT-02", "Sandstone Specialty", "130", "175", "sq.ft", "600x600 mm (25mm Calibrated)", "25mm Calibrated", "Sawn Smooth with Natural Warm Veins", "Hard Siliceous Sandstone (Modak Bed)", "Swimming Pool Decks, Sun Terraces & Verandahs", "12500", "/assets/sand-stone/MODAK-Sandstone-Sawn-Smooth.jpg", "Golden sunset hues featuring distinctive pink-orange swirls."],
    ["Kandla Grey Calibrated Sandstone Flagstones", "SND-PAT-03", "Sandstone Specialty", "115", "150", "sq.ft", "600x900 mm (22mm Calibrated)", "20-22mm Calibrated", "Hand-Split Riven Natural Face", "Dense Grey Quartzite Sandstone", "Contemporary Landscape Paving & Walkways", "18000", "/assets/sand-stone/White-Mint-Sandstone.jpg", "Consistent silver-grey tones blending seamlessly with modern minimalist gardens."],
    ["Autumn Brown Tumbled Antique Patio Pavers (150x200 mm)", "SND-PAT-04", "Sandstone Specialty", "140", "185", "sq.ft", "150x200 mm (30mm Tumbled)", "30mm Tumbled Paver", "Machine Tumbled Softened Edges", "Weather-Resistant Quartz Sandstone", "Old-World Cottage Pathways & Wine Cellar Courtyards", "5800", "/assets/sand-stone/slab1-600x500.jpg", "Soft, weathered cobblestones recreating ancient European village plazas."],
    ["Flamed Non-Slip Pool Coping Sandstone Slabs", "SND-PAT-05", "Sandstone Specialty", "185", "250", "sq.ft", "300x1000 mm (35mm Drop Face)", "35mm Drop-Nose Coping", "Thermal Flamed Anti-Slip Grip", "High-Quartz Density Sandstone", "Infinity Pool Edges, Jacuzzis & Resort Water Features", "3400", "/assets/sand-stone/Agra-Red-Sandstone-Sandblasted.jpg", "Thermal treated surface ensuring maximum grip when stepping wet out of pool waters."]
]

sandstone_sheet4 = [
    ["Hand-Carved Sandstone Geometric Jali Screen (25mm)", "SND-JAL-01", "Sandstone Specialty", "380", "520", "sq.ft", "600x1200 mm (25mm Thickness)", "25mm Carved Slab", "Double-Sided Pierced Openwork Lattice", "Homogeneous Fine-Grain Beige Sandstone", "Balcony Privacy Screens, Mandir Facades & Skylights", "450", "/assets/sand-stone/Agra-Red-Sandstone-Sandblasted.jpg", "Intricate pierced openwork screen filtering natural breeze while ensuring privacy."],
    ["Floral Arabesque Carved Sandstone Panel (40mm)", "SND-JAL-02", "Sandstone Specialty", "480", "650", "sq.ft", "900x900 mm (40mm Deep Carve)", "40mm Sculpted Slab", "Deep High-Relief Floral Carving", "Fine-Pore Cream Dholpur Sandstone", "Temple Shikharas, Villa Entryways & Feature Courtyards", "320", "/assets/sand-stone/MODAK-Sandstone-Sawn-Smooth.jpg", "Artisanal hand-sculpted lotus and paisley relief work by master Rajasthani craftsmen."],
    ["Classical Rajasthani Carved Sandstone Bracket (Todha)", "SND-JAL-03", "Sandstone Specialty", "850", "1150", "piece", "200x350x450 mm Solid Bracket", "200mm Solid Carved Block", "Hand-Sculpted Elephant/Peacock Motif", "Structural Red/Beige Sandstone Block", "Chhatri Support Brackets, Roof Overhangs & Gates", "280", "/assets/sand-stone/slab1-600x500.jpg", "Solid structural cantilever brackets carved according to historic Shilpa Shastras."],
    ["Traditional Fluted Sandstone Pillar with Carved Base", "SND-JAL-04", "Sandstone Specialty", "4200", "5800", "set", "250mm Dia x 2700mm Height (3-Piece)", "Monolithic Column Assembly", "Hand-Turned Fluted Column & Foliated Capital", "High-Bearing Capacity Quartzite Block", "Temple Mandaps, Haveli Courtyards & Grand Entrances", "120", "/assets/sand-stone/White-Mint-Sandstone.jpg", "Three-piece architectural column set complete with carved pedestal, fluted shaft, and capital."],
    ["Carved Sandstone Garden Planter Urn (600mm Height)", "SND-JAL-05", "Sandstone Specialty", "2400", "3200", "piece", "450mm Dia x 600mm Height", "Monolithic Hollowed Urn", "Hand-Carved Acanthus Leaf Rim & Fluted Basin", "Weather-Resistant Natural Sandstone", "Palace Lawns, Formal Estate Driveways & Patios", "180", "/assets/sand-stone/Autumn-Brown-Sandstone-1024x1024.jpg", "Monolithic stone urn carved from a single boulder, naturally aging with moss patina."]
]

sandstone_sheet5 = [
    ["Rate Preset", "25 - 30 mm Sawn Dholpur Beige Slabs", "25-30mm Sawn", "145", "195", "₹135 – ₹190 / sq.ft", "Thickness Preset", "Precision six-side sawn architectural grade for exterior facades"],
    ["Rate Preset", "40 - 50 mm Heavy Agra Red Walling Ashlar", "40-50mm Ashlar", "165", "220", "₹150 – ₹210 / sq.ft", "Thickness Preset", "Structural solid stone for boundary walls, fortresses & monuments"],
    ["Rate Preset", "20 - 25 mm Calibrated Autumn Brown Patio Slabs", "20-25mm Patio", "120", "160", "₹110 – ₹155 / sq.ft", "Thickness Preset", "Calibrated exterior paving slabs engineered for frost resistance"],
    ["Rate Preset", "25 mm Hand-Carved Pierced Jali Screens", "25mm Jali", "380", "520", "₹350 – ₹490 / sq.ft", "Thickness Preset", "Intricate pierced openwork lattice for screens and temple facades"],
    ["Rate Preset", "50 - 60 mm Hand-Split Driveway Cobbles", "50-60mm Cobbles", "110", "145", "₹95 – ₹135 / sq.ft", "Thickness Preset", "Heavy vehicular cobble paving for carriage paths and plazas"],
    ["Size", "600 x 900 mm (24x36 in Sawn)", "600x900mm", "", "", "", "Dimensions", "Standard architectural facade slab"],
    ["Size", "600 x 600 mm (24x24 in Calibrated)", "600x600mm", "", "", "", "Dimensions", "Square calibrated patio tile"],
    ["Size", "600 x 1200 mm (24x48 in Cladding)", "600x1200mm", "", "", "", "Dimensions", "Large format facade panel"],
    ["Size", "300 x 600 mm (12x24 in Ashlar)", "300x600mm", "", "", "", "Dimensions", "Traditional walling block"],
    ["Size", "100 x 100 mm (4x4 in Cobble)", "100x100mm", "", "", "", "Dimensions", "Driveway paving cobble unit"],
    ["Finish", "Six-Side Diamond Sawn Smooth Surface", "Sawn Smooth", "", "", "", "Texture Finish", "Precision machine-sawn surface with razor-sharp 90-degree edges"],
    ["Finish", "Fine Sandblasted Velvet Anti-Glare", "Sandblasted", "", "", "", "Texture Finish", "Uniform matte micro-stippling eliminating solar reflection"],
    ["Finish", "Hand-Chiseled Cleft / Rock-Face", "Hand-Chiseled", "", "", "", "Texture Finish", "Traditional hand-pitched cleft face evoking historic fort architecture"],
    ["Finish", "Thermal Flamed High-Traction Grip", "Thermal Flamed", "", "", "", "Texture Finish", "High heat treated crystal texture ensuring non-slip pool safety"],
    ["Finish", "Antique Machine-Tumbled Weathered Edges", "Tumbled", "", "", "", "Texture Finish", "Soft rounded edges and weathered face for cottage aesthetic"],
    ["Material", "Natural Quartzite Sandstone (Silica-Bonded)", "Quartzite Sandstone", "", "", "", "Formation", "Over 90% quartz content providing immense compressive resilience"],
    ["Material", "Vindhyan Geological Formation Sandstone", "Vindhyan Stone", "", "", "", "Origin", "Geological strata known for fine grain and rich mineral oxides"],
    ["Material", "Frost & Weatherproof Marine Grade Stone", "Frost Resistant", "", "", "", "Agro / Geo Standard", "Zero spalling under sub-zero freeze-thaw cycles globally"],
    ["Material", "Naturally Fireproof & Thermal Insulating", "Fireproof Stone", "", "", "", "Technical Standard", "Non-combustible natural barrier insulating interiors from heat"],
    ["Material", "100% Acid & Saline Air Corrosion Proof", "Corrosion Proof", "", "", "", "Technical Standard", "Immune to coastal salt-spray and acidic industrial urban rain"],
    ["Application", "Exterior Facades, Cladding & High-Rise Elevations", "Exterior Facades", "", "", "", "Application", "Dry-clad or wet-fixed stone cladding on modern towers"],
    ["Application", "Heritage Monuments, Forts & Temple Restorations", "Heritage & Temples", "", "", "", "Application", "Official stone for ASI conservation and monumental shrines"],
    ["Application", "Outdoor Patios, Terraces & Landscape Pathways", "Patios & Pathways", "", "", "", "Application", "Long-lasting barefoot terraces and scenic garden walkways"],
    ["Application", "Traditional Carved Jali Screens & Mandir Murals", "Carved Jali Murals", "", "", "", "Application", "Ornate privacy screens, chhatris, and sacred temple sanctums"],
    ["Application", "Heavy Vehicular Driveways, Mews & Public Plazas", "Driveways & Plazas", "", "", "", "Application", "Interlocking cobbles handling continuous heavy vehicle loading"],
    ["Heading", "Imperial Rajasthani Red & Dholpur Beige Sandstone", "", "", "", "", "Cover / Title", "Signature hero headline for sandstone catalogues"],
    ["Heading", "Architectural Sawn Cladding & Master Masons Craft", "", "", "", "", "Section Title", "Section headline for exterior facade specifications"],
    ["Heading", "Carved from the Timeless Vindhyan Quartzite Strata", "", "", "", "", "Cover / Title", "Narrative cover title emphasizing ancient geology"],
    ["Heading", "Engineered for Millennia of Architectural Grandeur", "", "", "", "", "Section Title", "Durability headline for monumental works"],
    ["Heading", "Handcrafted Jali Screens & Traditional Temple Stonework", "", "", "", "", "Section Title", "Artisanal headline for bespoke carvings"],
    ["Tagline", "Centuries of Grandeur • Unfading Natural Color • 100% Weatherproof", "", "", "", "", "Tagline", "Catalogue cover tagline"],
    ["Tagline", "The Living Canvas of India's Fortresses & Palaces", "", "", "", "", "Tagline", "Heritage stone catchphrase"],
    ["Tagline", "Precision Sawn for Modern Facades • Hand-Chiseled for Heritage", "", "", "", "", "Tagline", "Versatility tagline"],
    ["Tagline", "Frostproof • Heat Insulating • Zero Carbon Footprint", "", "", "", "", "Tagline", "Sustainable architecture tagline"],
    ["Tagline", "Sculpted by Royal Artisans • Built for Eternity", "", "", "", "", "Tagline", "Craftsmanship closing catchphrase"],
    ["Story", "The Geological Splendor of Vindhyan Sandstone", "", "", "", "", "Geology Story", "Formed over 500 million years ago, Rajasthan sandstone consists of dense quartz grains fused naturally under extreme tectonic pressures."],
    ["Story", "Mughal & Rajput Architectural Lineage", "", "", "", "", "Heritage Story", "From the Red Fort of Agra to the Amber Palace of Jaipur, our red and beige sandstone defines the architectural identity of northern India."],
    ["Story", "Generational Carving Masters of Dholpur & Bundi", "", "", "", "", "Artisan Story", "Master sculptors use centuries-old tools to carve delicate floral patterns into stone slabs, turning solid rock into lace-like jalis."],
    ["Story", "Eco-Friendly Sustainable Building Material", "", "", "", "", "Sustainability Story", "Extracted responsibly with zero toxic processing chemicals, natural sandstone produces a thermal mass that slashes air conditioning costs."],
    ["Story", "Global Landscape Architecture", "", "", "", "", "Global Story", "Exported to botanical gardens in the UK, civic plazas in Europe, and luxury villas in California, Rajasthan sandstone endures all climates."],
    ["Highlight", "High quartz content exceeding 92% providing extreme compressive strength and zero weathering", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Certified freeze-thaw and frost resistant for cold climates across North America and Europe", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Precision calibrated to +/- 1mm thickness ensuring rapid, flawless dry-cladding installations", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Naturally thermal insulating keeping interior living spaces up to 7°C cooler in peak summer", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Unfading natural mineral colors enriched by iron and silica oxides that never require painting or sealing", "", "", "", "", "Feature Highlight", "Key selling bullet point"]
]

# ==============================================================================
# 4. KOTA DORIA SPECIALTY (5 SHEETS)
# ==============================================================================

kotadoria_sheet1 = [
    ["Royal Gold Zari Khat Pure Silk-Cotton Saree (Crimson Red)", "KDR-BRD-01", "Kota Doria Specialty", "4850", "6500", "piece", "6.5m (Includes 80cm Running Blouse)", "Fine Silk-Cotton Weave", "Tested Electro-Gold Zari on Square Khat", "Pure Mulberry Silk Warp, Fine Cotton Weft", "Bridal Ensembles, Wedding Receptions & Grand Festivities", "45", "/assets/kota-doria/0X2A0389_db4c4b42-1d9b-405b-9ea0-664b5017af38.jpg", "Signature royal bridal drape featuring intricate gold zari butis hand-woven across 300 micro-khat grids."],
    ["Heritage Peacock Motif Royal Zari Kota Saree (Emerald Green)", "KDR-BRD-02", "Kota Doria Specialty", "5200", "7200", "piece", "6.5m (Includes 80cm Running Blouse)", "High Silk Content Khat", "Rich Heavy Zari Pallu with Meenakari Inlay", "80% Mulberry Silk, 20% Mercerized Cotton", "Festive Celebrations, Heritage Banquets & Receptions", "38", "/assets/kota-doria/0Q8A3880_97438f9f-513a-428a-99a4-3952c7ce0619.jpg", "Luminous emerald green handloom weave with traditional peacock zari motifs."],
    ["Royal Tissue Gold Border Kota Doria Saree (Sunset Coral)", "KDR-BRD-03", "Kota Doria Specialty", "4450", "5950", "piece", "6.5m (Includes 80cm Running Blouse)", "Tissue Silk Weave", "Tissue Zari Temple Border & Buti Dispersion", "Pure Silk Warp, Fine Combed Cotton Weft", "Cocktail Soirees, Sangeet Nights & Fine Boutiques", "55", "/assets/kota-doria/0X2A0415.jpg", "Translucent gossamer drape reflecting a golden shimmer across delicate cotton checks."],
    ["Grand Wedding Zari Brocade Kota Doria Saree (Rani Pink)", "KDR-BRD-04", "Kota Doria Specialty", "5800", "7800", "piece", "6.5m (Includes 80cm Running Blouse)", "Ultra-Fine 120s Count Weave", "Dense Real Gold Electroplated Zari Pallu", "Mulberry Silk Warp with Zari Intertwined Weft", "Bridal Trousseau, Royal Weddings & High Fashion Runways", "25", "/assets/kota-doria/3E9A1251.jpg", "Masterpiece heirloom weave representing the pinnacle of Kaithun pit-loom artisanship."],
    ["Antique Gold Zari Border Mustard Kota Doria Saree", "KDR-BRD-05", "Kota Doria Specialty", "3950", "5200", "piece", "6.5m (Includes 80cm Running Blouse)", "Classic Silk-Cotton Khat", "Matte Antique Gold Zari Border", "Fine Silk-Cotton Blend (GI Certified)", "Haldi Ceremonies, Morning Poojas & Cultural Gatherings", "60", "/assets/kota-doria/3E9A3098_b15c9d2f-48e0-47f5-a0bc-4d875a593358.jpg", "Radiant mustard yellow weave accented with vintage antique-gold zari borders."]
]

kotadoria_sheet2 = [
    ["Hand-Block Sanganeri Floral Pure Cotton Saree (Indigo Blue)", "KDR-BLK-01", "Kota Doria Specialty", "1650", "2250", "piece", "6.2m (Includes Unstitched Blouse)", "100% Pure Cotton Weave", "Hand-Block Printed with Natural Indigo Dye", "100% Fine Combed Cotton (Lightweight Gossamer)", "Summer Daytime Wear, Casual Elegance & Office Drape", "120", "/assets/kota-doria/3E9A3118_b08d3368-2415-46ff-b6ea-7ffea3b5c65f.jpg", "Cool, breathable pure cotton doria saree stamped with hand-carved teakwood blocks."],
    ["Bagru Natural Earth Dye Block Print Saree (Kashish & Madder)", "KDR-BLK-02", "Kota Doria Specialty", "1850", "2500", "piece", "6.2m (Includes Unstitched Blouse)", "Fine Cotton Khat Weave", "Traditional Dabu Mud-Resist Block Print", "100% Eco-Friendly Organic Cotton", "Art Gallery Openings, Sustainable Fashion & Daily Comfort", "85", "/assets/kota-doria/3E9A7095_81bf7ad2-019a-4c2f-a9cb-4be71a1c97a8.jpg", "Natural kashish and madder red dyes pressed onto airy cotton doria squares."],
    ["Pastel Floral Hand-Block Kota Saree (Blush Peach)", "KDR-BLK-03", "Kota Doria Specialty", "1550", "2100", "piece", "6.2m (Includes Unstitched Blouse)", "Light Summer Cotton", "Multi-Color Mughal Floral Buta Print", "Superfine Breathable Cotton Yarn", "Garden Brunches, High Teas & Festive Gatherings", "140", "/assets/kota-doria/3E9A7105_e6ac8a5e-638e-4ec2-9e8c-5291be1a0c4f.jpg", "Delicate floral bootis floating gracefully on translucent square check textures."],
    ["Monochrome Ajrakh Hand-Block Kota Saree (Black & Ivory)", "KDR-BLK-04", "Kota Doria Specialty", "1950", "2650", "piece", "6.2m (Includes Unstitched Blouse)", "Mercerized Cotton Khat", "14-Stage Hand-Block Ajrakh Geometric Pattern", "High-Twist Fine Cotton Weft", "Formal Seminars, Literary Events & Designer Ensembles", "75", "/assets/kota-doria/3E9A7124_b5156d95-8164-4e4b-9e4a-b50a22ec230c.jpg", "Intricate geometric Ajrakh hand-stamping executed on pure cotton square khats."],
    ["Contemporary Polka Dot Handloom Cotton Saree (Mint Green)", "KDR-BLK-05", "Kota Doria Specialty", "1480", "1980", "piece", "6.2m (Includes Unstitched Blouse)", "Light Daily Cotton Weave", "Minimalist Gold Foil & Discharge Block Print", "Pure Cotton Warp & Weft", "Corporate Casuals, College Events & Festive Gifts", "160", "/assets/kota-doria/3E9A7133_d5aeb45c-2015-4fa2-a0e2-66aa3c8e5473.jpg", "Playful contemporary polka dots rendered on refreshing mint green gossamer cotton."]
]

kotadoria_sheet3 = [
    ["Gossamer Silver Zari Pure Silk-Tissue Dupatta (Ivory)", "KDR-DUP-01", "Kota Doria Specialty", "1850", "2450", "piece", "2.5m x 1.0m (Standard Dupatta)", "Tissue Silk Blend", "Fine Silver Zari Warp with Intricate Kiran Border", "Pure Mulberry Silk & Mercerized Cotton", "Festive Layering, Anarkali Suits & Luxury Fusion Wear", "95", "/assets/kota-doria/3T1A3984_675e0050-dfa8-4c07-9da5-e11a21e4ea4d.jpg", "Feather-light ivory dupatta shimmering with electroplated silver zari."],
    ["Gold Zari Border Hand-Dyed Leheriya Dupatta (Multi-Color)", "KDR-DUP-02", "Kota Doria Specialty", "1650", "2200", "piece", "2.5m x 1.0m (Standard Dupatta)", "Silk-Cotton Khat Weave", "Traditional Rajasthani Tie-Dye Diagonal Leheriya", "Pure Silk Warp, Fine Cotton Weft", "Teej, Gangaur, Festive Poojas & Ethnic Layering", "130", "/assets/kota-doria/3T1A4058_72a08271-9ec7-4638-b118-2ad34a2e5d95.jpg", "Vibrant Rajasthani festive tie-dye diagonals over signature translucent checks."],
    ["Hand-Embroidered Chikankari Kota Doria Stole (Powder Blue)", "KDR-DUP-03", "Kota Doria Specialty", "2100", "2800", "piece", "2.2m x 0.8m (Stole)", "Superfine Cotton Weave", "Delicate Lucknowi Chikankari Shadow Work", "100% Breathable Combed Cotton", "Evening Wear, Indo-Western Fusion & Summer Scarves", "70", "/assets/kota-doria/632A0088.jpg", "Exquisite union of Lucknowi hand-embroidery on authentic Kaithun cotton doria."],
    ["Gota Patti Embellished Kota Doria Festive Dupatta (Marigold)", "KDR-DUP-04", "Kota Doria Specialty", "2250", "3000", "piece", "2.5m x 1.0m (Standard Dupatta)", "Silk-Cotton Khat Weave", "Handcrafted Gota Patti Applique & Pearl Tassels", "Fine Mulberry Silk & Combed Cotton", "Haldi Functions, Mehendi Celebrations & Sangeet", "85", "/assets/kota-doria/632A0089.jpg", "Handcrafted golden gota ribbons stitched by artisan clusters across Rajasthan."],
    ["Classic Zari Border Solid Pastel Kota Dupatta (Rose Pink)", "KDR-DUP-05", "Kota Doria Specialty", "1250", "1680", "piece", "2.5m x 0.9m (Dupatta)", "Standard Silk-Cotton Khat", "Woven Metallic Zari Border with Hand-Knotted Fringes", "Mercerized Cotton & Silk Blend", "Everyday Salwar Suits, Office Kurtas & Casual Mix-Match", "180", "/assets/kota-doria/632A4096.jpg", "Soft, elegant solid pastel drape elevating everyday salwar kameez ensembles."]
]

kotadoria_sheet4 = [
    ["3-Piece Unstitched Luxury Embroidered Salwar Suit (Teal)", "KDR-SUT-01", "Kota Doria Specialty", "2850", "3800", "set", "Kurta: 2.5m, Salwar: 2.5m, Dupatta: 2.5m", "Silk-Cotton Khat Weave", "Neckline Resham Embroidery & Zari Border Dupatta", "Pure Silk-Cotton Kurta, Shantoon Bottom, Doria Dupatta", "Boutique Pret Wear, Festive Gatherings & Family Dinners", "65", "/assets/kota-doria/0X2A0389_db4c4b42-1d9b-405b-9ea0-664b5017af38.jpg", "Complete 3-piece designer unstitched suit material with matching doria dupatta."],
    ["Hand-Block Printed Summer Cotton Suit Set (Marigold Yellow)", "KDR-SUT-02", "Kota Doria Specialty", "1950", "2600", "set", "Kurta: 2.5m, Bottom: 2.5m, Dupatta: 2.5m", "100% Fine Cotton Weave", "Floral Hand-Block Print with Zari Border Dupatta", "Pure Breathable Cotton Throughout", "Daily Office Wear, Summer Comfort & Casual Outings", "110", "/assets/kota-doria/0Q8A3880_97438f9f-513a-428a-99a4-3952c7ce0619.jpg", "Airy cotton salwar kameez fabric tailored for scorching tropical summers."],
    ["Gota Patti Zardozi Work Festive Kurta Fabric Set (Wine Red)", "KDR-SUT-03", "Kota Doria Specialty", "3450", "4600", "set", "Kurta: 2.5m, Bottom: 2.5m, Dupatta: 2.5m", "Rich Silk-Cotton Khat", "Heavy Zardozi Hand-Work Neckline & Gota Hem", "High Silk Content Fabric with Crepe Bottom", "Karwa Chauth, Diwali Gatherings & Wedding Functions", "45", "/assets/kota-doria/0X2A0415.jpg", "Opulent wine red fabric adorned with handcrafted metallic zardozi needlework."],
    ["Contemporary Digital Floral Printed Kota Suit (Lavender)", "KDR-SUT-04", "Kota Doria Specialty", "2150", "2850", "set", "Kurta: 2.5m, Bottom: 2.5m, Dupatta: 2.5m", "Light Silk-Cotton Weave", "High-Resolution Watercolor Floral Digital Print", "Silk-Cotton Translucent Fabric", "Kitty Parties, Weekend Brunches & Modern Boutique Pret", "90", "/assets/kota-doria/3E9A1251.jpg", "Fresh watercolor floral digital graphics rendered over transparent square checks."],
    ["Unstitched Chanderi Bottom & Kota Doria Suit (Pistachio Green)", "KDR-SUT-05", "Kota Doria Specialty", "2650", "3500", "set", "Kurta: 2.5m, Bottom: 2.5m, Dupatta: 2.5m", "Silk-Cotton Doria", "Minimalist Thread Buti Weaving & Gold Zari Edging", "Pure Silk-Cotton with Chanderi Silk Bottom", "Formal Workplace Wear, Festive Luncheons & Gifting", "80", "/assets/kota-doria/3E9A3098_b15c9d2f-48e0-47f5-a0bc-4d875a593358.jpg", "Subtle metallic zari edging complemented by rich Chanderi silk bottom fabric."]
]

kotadoria_sheet5 = [
    ["Rate Preset", "Fine Silk-Cotton Royal Gold Zari Khat", "Royal Gold Zari", "4850", "6500", "₹4,200 – ₹6,800", "Weaving Preset", "Signature bridal handloom weave with 300 square micro-khats and gold zari"],
    ["Rate Preset", "Traditional Hand-Block Printed Cotton Saree", "Hand-Block Cotton", "1650", "2250", "₹1,400 – ₹2,400", "Weaving Preset", "Natural dye hand-block prints on lightweight pure cotton doria"],
    ["Rate Preset", "Gossamer Silver Zari Tissue Dupatta", "Silver Tissue", "1850", "2450", "₹1,500 – ₹2,600", "Weaving Preset", "Feather-light translucent dupatta shimmering with tested silver zari"],
    ["Rate Preset", "3-Piece Unstitched Embroidered Suit Material", "3-Pc Suit Set", "2850", "3800", "₹2,400 – ₹3,900", "Weaving Preset", "Complete kurta, bottom and matching doria dupatta ensemble"],
    ["Rate Preset", "Pure Silk Tissue Heirloom Masterpiece Saree", "Heirloom Tissue", "6800", "8900", "₹5,800 – ₹9,500", "Weaving Preset", "Ultra-dense real zari weaving by National Award master weavers of Kaithun"],
    ["Size", "6.5 m Saree (Includes 80 cm Running Blouse)", "6.5m Saree", "", "", "", "Saree Dimensions", "Full drape saree with matching unstitched blouse piece"],
    ["Size", "6.2 m Standard Summer Drape Saree", "6.2m Saree", "", "", "", "Saree Dimensions", "Comfortable daily wear saree length"],
    ["Size", "2.5 m x 1.0 m Luxury Dupatta", "2.5m Dupatta", "", "", "", "Dupatta Dimensions", "Generous full-width dupatta for formal layering"],
    ["Size", "2.2 m x 0.8 m Lightweight Stole", "2.2m Stole", "", "", "", "Stole Dimensions", "Contemporary compact stole for neck wrap and styling"],
    ["Size", "3-Pc Suit Material (2.5m + 2.5m + 2.5m)", "3-Pc Suit Material", "", "", "", "Suit Dimensions", "Three full cuts for tailored tunic, salwar and dupatta"],
    ["Finish", "Tested Electro-Gold Zari on Square Khat", "Electro-Gold Zari", "", "", "", "Zari Finish", "Micro-plated non-tarnishing gold zari woven across square lattice grids"],
    ["Finish", "Fine Silver Zari with Traditional Kiran Fringes", "Silver Zari", "", "", "", "Zari Finish", "Delicate metallic silver shimmer finished with artisan edge fringes"],
    ["Finish", "Authentic Sanganeri & Bagru Hand-Block Print", "Hand-Block Print", "", "", "", "Dyeing Finish", "Hand-pressed wooden block motifs using natural botanical pigments"],
    ["Finish", "Traditional Rajasthani Tie-Dye Leheriya Lines", "Leheriya Tie-Dye", "", "", "", "Dyeing Finish", "Dynamic diagonal festive waves hand-dyed in authentic Jaipur vats"],
    ["Finish", "Intricate Handcrafted Gota Patti Needlework", "Gota Patti", "", "", "", "Embellishment", "Traditional ribbon-applique hand-sewn onto lightweight sheer checks"],
    ["Material", "Pure Mulberry Silk Warp, Fine Cotton Weft", "Silk Warp / Cotton Weft", "", "", "", "Yarn Composition", "Silk warp provides strength and luster; cotton weft delivers airy comfort"],
    ["Material", "100% Superfine Combed Cotton (100s-120s Count)", "100% Superfine Cotton", "", "", "", "Yarn Composition", "Ultra-fine count combed cotton yarn for sheer summer softness"],
    ["Material", "Authentic Geographical Indication (GI) Certified", "GI Certified Handloom", "", "", "", "Certification", "Government certified authentic handloom product of Kota-Kaithun clusters"],
    ["Material", "Tested Non-Tarnishing Metallic Zari Threads", "Tested Metallic Zari", "", "", "", "Yarn Standard", "High-durability zari threads tested for colorfastness and luster retention"],
    ["Material", "Natural Vegetable & Botanical Eco-Friendly Dyes", "Natural Eco-Dyes", "", "", "", "Dye Standard", "Zero toxic synthetic chemicals; safe for sensitive skin in hot climates"],
    ["Application", "Bridal Ensembles, Wedding Drapes & High-End Luxury", "Bridal & Luxury", "", "", "", "Occasion", "Exquisite heirloom sarees for bride, mother of the bride & royalty"],
    ["Application", "Festive Celebrations, Temple Poojas & Cultural Rites", "Festive Occasions", "", "", "", "Occasion", "Vibrant festive attire for Diwali, Teej, Karwa Chauth & weddings"],
    ["Application", "Summer Daytime Wear & Breathable Office Elegance", "Summer Daytime", "", "", "", "Occasion", "Airy, graceful drapes keeping the wearer cool in peak summer heat"],
    ["Application", "Designer Boutique Pret & High-Fashion Runways", "Boutique Collections", "", "", "", "Occasion", "Contemporary fusion wear, tunics, stoles and evening ensembles"],
    ["Application", "Gifting & Heritage Wedding Trousseau Collections", "Trousseau Gifting", "", "", "", "Occasion", "Prestigious gift presentation for festive hampers and celebrations"],
    ["Heading", "Imperial Kota Doria Handloom Heritage", "", "", "", "", "Cover / Title", "Signature hero headline for textile catalogue covers"],
    ["Heading", "The Ancient Mathematics of the Square Khat Weave", "", "", "", "", "Section Title", "Section headline celebrating the unique grid structure"],
    ["Heading", "Woven from Pure Silk & Combed Cotton on Kaithun Pit Looms", "", "", "", "", "Cover / Title", "Narrative cover title honoring traditional handloom artisans"],
    ["Heading", "Geographical Indication (GI) Certified Royal Masterpieces", "", "", "", "", "Section Title", "Certification headline for boutique buyers"],
    ["Heading", "From Royal Courtyards to Modern Haute Couture", "", "", "", "", "Section Title", "Fashion evolution headline"],
    ["Tagline", "Weightless Elegance • Tested Gold Zari • Master Handloom", "", "", "", "", "Tagline", "Catalogue cover tagline"],
    ["Tagline", "Whispers of Silk • Breath of Cotton • Glory of Zari", "", "", "", "", "Tagline", "Poetic textile catchphrase"],
    ["Tagline", "The Legendary Square Khat Weave of Rajasthan", "", "", "", "", "Tagline", "Cultural heritage tagline"],
    ["Tagline", "Cool Comfort in the Desert Sun • Regal Radiance by Night", "", "", "", "", "Tagline", "Versatility catchphrase"],
    ["Tagline", "Every Saree Tells the Story of a Master Weaver's Hand", "", "", "", "", "Tagline", "Artisan dedication catchphrase"],
    ["Story", "The Legendary Kaithun Pit-Loom Weaving Tradition", "", "", "", "", "Artisan Story", "For over three centuries, master weaving families in Kaithun have practiced the mathematical throw-shuttle pit-loom technique that produces the iconic square khat."],
    ["Story", "The Unique Alchemy of Silk and Cotton", "", "", "", "", "Craft Story", "By interlacing raw silk in the warp for structural strength with fine combed cotton in the weft for moisture absorption, Kota Doria achieves unmatched airy drape."],
    ["Story", "Royal Patronage of Maharao Kishore Singh of Kota", "", "", "", "", "History Story", "In the 17th century, the royals of Kota brought master weavers from Mysore to establish handloom guilds that created drapes fit for maharanis."],
    ["Story", "The Geographic Indication of Origin (GI Tag)", "", "", "", "", "Heritage Story", "Protected under Indian GI laws, genuine Kota Doria can only be hand-woven within designated artisan clusters in Kota and Baran districts of Rajasthan."],
    ["Story", "Sustainable Slow Fashion Handloom Revival", "", "", "", "", "Sustainability Story", "Operating on human-powered wooden looms with zero electricity and natural botanical dyes, Kota Doria represents the gold standard of sustainable ethical fashion."],
    ["Highlight", "Unique square 'khat' grid weave created by 14 cotton and 4 silk yarns for featherlight gossamer feel", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Authentic Geographical Indication (GI) certified product hand-woven by master artisan clusters", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Tested electro-gold and silver zari threads guaranteed against tarnishing or blackening over decades", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Naturally breathable weave providing unmatched cool ventilation in hot and humid climates", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Pre-treated with onion-juice sizing on the loom for crisp drape that softens gracefully with every wash", "", "", "", "", "Feature Highlight", "Key selling bullet point"]
]

# ==============================================================================
# 5. GENERAL / COMMERCIAL ENTERPRISE (5 SHEETS)
# ==============================================================================

general_sheet1 = [
    ["Apex Pro Hybrid Active Noise Cancelling Headphones", "ENT-AUD-01", "Consumer Electronics", "8499", "11999", "piece", "Over-Ear (40mm Drivers)", "Flagship Pro Grade", "Matte Anodized Aluminum with Memory Foam", "Aircraft-Grade Aluminum & Protein Leather", "Audiophile Listening, Travel & Remote Productivity", "420", "/assets/garlic/garlic-01.jpeg", "Studio-grade wireless headphones with 45-hour battery life and 35dB active noise cancellation."],
    ["SoundCore Pulse Waterproof Bluetooth Speaker (30W)", "ENT-AUD-02", "Consumer Electronics", "3499", "4999", "piece", "Portable Cylinder (80x190 mm)", "IPX7 Waterproof", "Ruggedized Textured Fabric & Silicon Endcaps", "Impact-Resistant Polymer & Waterproof Mesh", "Outdoor Adventures, Poolside Gatherings & Travel", "850", "/assets/garlic/garlic-02.jpeg", "Deep bass 360-degree wireless outdoor speaker engineered for rugged all-weather playback."],
    ["Aura True Wireless ANC Earbuds with Spatial Audio", "ENT-AUD-03", "Consumer Electronics", "4299", "5999", "piece", "In-Ear Ergonomic Fit", "Hi-Res Audio Certified", "Pearl Ceramic Matte Shell with Metal Accents", "Bio-Cellulose Dynamic Drivers & Ceramic Casing", "Daily Commute, Gym Fitness & Video Conferencing", "1100", "/assets/garlic/garlic-03.jpeg", "Ultra-compact wireless earbuds with custom dynamic drivers and triple-microphone beamforming."],
    ["StudioMaster USB-C Condenser Microphone Kit", "ENT-AUD-04", "Consumer Electronics", "5499", "7499", "piece", "Desktop Stand (24-bit/192kHz)", "Broadcast Studio Grade", "All-Metal Satin Black Chassis with Pop Filter", "Heavy Zinc Alloy Die-Cast Body", "Podcasting, Studio Vocals & Professional Streaming", "350", "/assets/garlic/garlic-04.jpeg", "Zero-latency 24-bit broadcast condenser microphone with cardioid polar pickup pattern."],
    ["Smart Multi-Room Wireless Audio Streaming Amplifier", "ENT-AUD-05", "Consumer Electronics", "12999", "16999", "piece", "Compact 2x100W Desktop Chassis", "Audiophile Class-D", "Brushed Silver Aluminum Front Plate with OLED", "Toroidal Transformer & High-End DAC Stage", "Home Theater Audio, Hi-Fi Speakers & Smart Living", "180", "/assets/garlic/garlic-05.jpeg", "High-power wireless streaming amplifier supporting AirPlay 2, Spotify Connect, and Lossless FLAC."]
]

general_sheet2 = [
    ["Nordic Minimalist Solid White Oak Lounge Chair", "ENT-FUR-01", "Furniture & Living", "16500", "22500", "piece", "780 x 750 x 820 mm", "Solid Wood Handcrafted", "Natural Ultra-Matte Eco Hardwax Oil", "FSC Certified Grade-A European White Oak", "Living Room Seating, Executive Cabins & Boutique Cafes", "85", "/assets/garlic/garlic-02.jpeg", "Ergonomically contoured solid oak armchair with mortise and tenon joinery."],
    ["Kyoto Low Platform Solid Teak Bed Frame (King Size)", "ENT-FUR-02", "Furniture & Living", "38000", "49500", "piece", "King Size (1800 x 2000 mm)", "Solid Teak Wood", "Warm Honey Teak Satin Finish", "100% Seasoned Plantation Teak Wood", "Master Bedrooms, Luxury Villas & Eco Resorts", "45", "/assets/garlic/garlic-03.jpeg", "Japanese-inspired platform bed frame with floating perimeter ledges."],
    ["Linear Slat Acoustic Oak Dining Table (6-Seater)", "ENT-FUR-03", "Furniture & Living", "24500", "32000", "piece", "1800 x 900 x 760 mm", "Engineered Solid Wood", "Heat & Spill Resistant Matte Lacquer", "American White Oak Top with Powder-Coated Steel Base", "Dining Rooms, Modern Meeting Rooms & Co-Working Spaces", "60", "/assets/garlic/garlic-04.jpeg", "Heavy solid oak slab table surface set atop minimalist architectural metal legs."],
    ["Modular Curved Sectional Sofa in Boucle Fabric", "ENT-FUR-04", "Furniture & Living", "45000", "58000", "piece", "3-Piece Modular Set (2800 mm)", "High-Density Foam Core", "Textured Heavyweight Off-White Boucle", "Kiln-Dried Hardwood Frame with Pocket Springs", "Contemporary Living Rooms, Penthouse Lounges & Lofts", "30", "/assets/garlic/garlic-05.jpeg", "Deep, cloud-like modular curved sectional sofa offering modern sculptural comfort."],
    ["Architectural Fluted Walnut Sideboard & Media Console", "ENT-FUR-05", "Furniture & Living", "21000", "28000", "piece", "1600 x 450 x 600 mm", "Solid Wood Veneer", "Rich Natural American Walnut Oil Finish", "MDF Core with Natural Walnut Wood Slats & Brass Pulls", "Living Room Entertainment, Dining Credenzas & Foyers", "55", "/assets/garlic/garlic-01.jpeg", "Four-door fluted media credenza with soft-close European hinges and cable management ports."]
]

general_sheet3 = [
    ["Botanical Cellular Radiance Vitamin C Serum (30ml)", "ENT-BEA-01", "Cosmetics & Skincare", "1250", "1650", "bottle", "30 ml Dropper Bottle", "Clinical Dermatological Grade", "Concentrated Amber Glass Purity Finish", "15% L-Ascorbic Acid, Ferulic Acid & Kakadu Plum", "Daily Morning Anti-Aging, Dark Spot Correction & Brightening", "950", "/assets/garlic/garlic-03.jpeg", "Stabilized antioxidant serum clinically formulated to fade pigmentation and boost collagen."],
    ["Deep Marine Collagen Restorative Night Cream (50g)", "ENT-BEA-02", "Cosmetics & Skincare", "1650", "2200", "jar", "50 g Frosted Glass Jar", "Intensive Barrier Repair", "Velvety Whipped Cream Emulsion", "Marine Hydrolyzed Collagen, Squalane & Peptides", "Overnight Skin Plumping, Wrinkle Reduction & Deep Hydration", "650", "/assets/garlic/garlic-04.jpeg", "Rich night balm nourishing skin overnight with multi-molecular weight hyaluronic acid."],
    ["Wild Rosehip & Cold-Pressed Argan Facial Elixir (30ml)", "ENT-BEA-03", "Cosmetics & Skincare", "1450", "1950", "bottle", "30 ml Pipette Dropper", "100% Pure Organic Cold-Pressed", "Ultra-Light Fast Absorbing Dry Oil", "Chilean Rosehip Seed Oil & Moroccan Argan Oil", "Gua Sha Facial Massage, Dry Skin Rejuvenation & Glow", "820", "/assets/garlic/garlic-05.jpeg", "Golden botanical elixir packed with essential fatty acids that sinks in without greasy residue."],
    ["Detoxifying French Green Clay & Matcha Purifying Mask", "ENT-BEA-04", "Cosmetics & Skincare", "850", "1150", "jar", "100 g Sustainable Aluminum Jar", "Pore Clarifying Clay", "Smooth Creamy Mineral Paste", "Montmorillonite Green Clay & Uji Matcha Extract", "Weekly Pore Decongesting, Blemish Control & Oil Balancing", "1200", "/assets/garlic/garlic-01.jpeg", "Non-drying mineral clay mask that purifies pores while soothing inflamed skin with green tea."],
    ["Ultra-Shield Hydrating Daily Mineral Sunscreen SPF 50+", "ENT-BEA-05", "Cosmetics & Skincare", "950", "1280", "tube", "50 ml Airless Pump Tube", "Broad Spectrum PA++++", "Zero White-Cast Dewy Invisible Shield", "Non-Nano Zinc Oxide & Niacinamide Complex", "Daily Photoprotection, Blue Light Shielding & Primer Base", "1500", "/assets/garlic/garlic-02.jpeg", "Lightweight, non-nano mineral sun protection that doubles as a hydrating makeup primer."]
]

general_sheet4 = [
    ["Pure Mulberry Silk Hand-Rolled Scarf (Hermes Floral)", "ENT-APP-01", "Apparel & Accessories", "2850", "3800", "piece", "90 x 90 cm (Square Silk)", "16 Momme Twill Silk", "Hand-Rolled & Sewn Edge Hemming", "100% Grade 6A Pure Mulberry Silk", "Luxury Neck Wrap, Handbag Accent & Evening Gala Elegance", "240", "/assets/garlic/garlic-04.jpeg", "Lustrous 16-momme silk twill scarf printed with botanical artwork and hand-rolled borders."],
    ["Double-Faced Cashmere Wool Minimalist Overcoat (Camel)", "ENT-APP-02", "Apparel & Accessories", "14500", "19500", "piece", "Regular Fit (Sizes: S, M, L, XL)", "Pure Mongolian Cashmere", "Hand-Stitched Double-Faced Fabric", "90% Virgin Wool, 10% Grade-A Cashmere", "Winter Executive Travel, Formal Gala & Everyday Luxury", "75", "/assets/garlic/garlic-05.jpeg", "Unlined double-faced cashmere wool coat draped for timeless tailored elegance."],
    ["Full-Grain Vegetable Tanned Leather Messenger Bag", "ENT-APP-03", "Apparel & Accessories", "6800", "8900", "piece", "380 x 280 x 90 mm (Fits 15in Laptop)", "Heavy Full-Grain Leather", "Hand-Burnished Natural Patina Edges", "Vegetable-Tanned Cowhide with Solid Brass Hardware", "Executive Business Commute, Tech Gear & Everyday Carry", "160", "/assets/garlic/garlic-01.jpeg", "Handcrafted leather briefcase engineered to develop a rich, personal patina over decades."],
    ["Tailored Supima Cotton Poplin Classic Shirt (Crisp White)", "ENT-APP-04", "Apparel & Accessories", "2450", "3200", "piece", "Slim & Classic Fit (38 - 44)", "120/2 Two-Ply Supima Cotton", "Easy-Iron Silky Luster Sheen", "100% American Long-Staple Supima Cotton", "Corporate Boardrooms, Formal Events & Smart Casuals", "480", "/assets/garlic/garlic-02.jpeg", "Silky soft two-ply Supima poplin tailored with genuine mother-of-pearl buttons."],
    ["Handcrafted Goodyear Welted Leather Chelsea Boots", "ENT-APP-05", "Apparel & Accessories", "7499", "9999", "pair", "Sizes: UK 7 - UK 11", "Goodyear Welted Construction", "Hand-Polished Aniline Leather Finish", "Italian Calfskin Leather Upper with Dainite Rubber Sole", "All-Weather City Commute, Sartorial Styling & Formal Casual", "190", "/assets/garlic/garlic-03.jpeg", "Resoleable Goodyear welted boots crafted with supple Italian calfskin and elastic gussets."]
]

general_sheet5 = [
    ["Rate Preset", "Flagship Enterprise Product Tier A", "Tier A Flagship", "8499", "11999", "₹7,500 – ₹12,000", "Commercial Preset", "Top-tier flagship enterprise specification with premium finishes and components"],
    ["Rate Preset", "Mid-Range Commercial Product Tier B", "Tier B Mid-Range", "3499", "4999", "₹3,000 – ₹5,200", "Commercial Preset", "Balanced price-performance product specification for broad consumer reach"],
    ["Rate Preset", "Essential Value Commercial Tier C", "Tier C Essential", "1250", "1650", "₹1,000 – ₹1,800", "Commercial Preset", "High-volume consumer essential specification with accessible price point"],
    ["Rate Preset", "Custom Bespoke Artisan Grade Tier S", "Tier S Bespoke", "16500", "22500", "₹14,500 – ₹24,000", "Commercial Preset", "Handcrafted artisan specification built with rare sustainably sourced materials"],
    ["Rate Preset", "Luxury Couture / Audiophile Edition", "Luxury Edition", "38000", "49500", "₹34,000 – ₹55,000", "Commercial Preset", "Ultra-luxury connoisseur benchmark specification with verified origin certification"],
    ["Size", "Standard Desktop / Countertop Footprint", "Desktop Standard", "", "", "", "Form Factor", "Standard compact footprint for residential or office placement"],
    ["Size", "Large Format Living & Commercial Scale", "Large Scale", "", "", "", "Form Factor", "Spacious dimensions designed for primary living or dining spaces"],
    ["Size", "Ultra-Compact Portable Travel Size", "Portable Compact", "", "", "", "Form Factor", "Ergonomic pocketable or travel-ready lightweight dimensions"],
    ["Size", "Ergonomic Medium Form Factor", "Medium Form", "", "", "", "Form Factor", "Optimized human-scale dimensions balancing comfort and spatial efficiency"],
    ["Size", "Modular Scalable Unit Architecture", "Modular Scale", "", "", "", "Form Factor", "Expandable modular system tailored to custom architectural layouts"],
    ["Finish", "Matte Anodized Metallic Surface", "Anodized Matte", "", "", "", "Surface Finish", "Scratch-resistant electro-chemically stabilized matte metallic surface"],
    ["Finish", "Hand-Buffed Natural Eco Hardwax Oil", "Hardwax Oil", "", "", "", "Surface Finish", "Non-toxic breathable plant-oil finish accentuating organic wood grain"],
    ["Finish", "Precision Fluted Architectural Linear Slat", "Fluted Slats", "", "", "", "Surface Finish", "Tactile machine-fluted profile creating dramatic shadow lines"],
    ["Finish", "Hand-Rolled & Sewn Edge Artisan Hem", "Hand-Rolled Hem", "", "", "", "Surface Finish", "Couture hand-sewn rounded seam executed by master textile artisans"],
    ["Finish", "Hand-Burnished Natural Patina Edges", "Burnished Patina", "", "", "", "Surface Finish", "Wax-polished raw leather edges aging into a deep golden patina"],
    ["Material", "FSC-Certified Sustainable Hardwood", "FSC Hardwood", "", "", "", "Raw Material", "100% responsibly harvested European timber preserving natural forest biodiversity"],
    ["Material", "Recycled Aircraft-Grade Aluminum Alloy", "Recycled Aluminum", "", "", "", "Raw Material", "Precision CNC-machined aerospace alloy combining high rigidity with lightness"],
    ["Material", "Grade 6A Pure Mulberry Silk (16 Momme)", "Mulberry Silk 6A", "", "", "", "Raw Material", "Long-fiber natural mulberry silk offering hypoallergenic softness"],
    ["Material", "Pure Botanical Cold-Pressed Plant Actives", "Cold-Pressed Actives", "", "", "", "Raw Material", "Unrefined, virgin cold-pressed botanical oils retaining full vitamin potency"],
    ["Material", "Vegetable-Tanned Full-Grain Cowhide", "Veg-Tan Leather", "", "", "", "Raw Material", "Environmentally clean bark-tanned leather free from toxic chromium salts"],
    ["Application", "Executive Workspaces, Boardrooms & Studios", "Executive Workspaces", "", "", "", "Commercial Use", "High-performance equipment and furniture engineered for modern enterprise productivity"],
    ["Application", "Luxury Hospitality, Boutique Hotels & Spas", "Hospitality & Spas", "", "", "", "Commercial Use", "Commercial-grade durability paired with five-star residential aesthetic"],
    ["Application", "Modern Residential Living & Interior Architecture", "Residential Living", "", "", "", "Commercial Use", "Timeless architectural objects elevating contemporary home sanctuaries"],
    ["Application", "Global B2C E-Commerce & Retail Flagships", "Retail Flagships", "", "", "", "Commercial Use", "High-conversion consumer goods ready for omni-channel global distribution"],
    ["Application", "Corporate Gifting & VIP Client Presentation", "Corporate Gifting", "", "", "", "Commercial Use", "Prestige executive gifting presented in sustainable luxury gift packaging"],
    ["Heading", "Enterprise Benchmark & Innovations Catalogue", "", "", "", "", "Cover / Title", "Signature hero title for commercial multi-category catalogues"],
    ["Heading", "Engineered Precision Meets Sustainable Luxury", "", "", "", "", "Section Title", "Section headline uniting performance with environmental ethics"],
    ["Heading", "Designed for the Demands of Modern Global Living", "", "", "", "", "Cover / Title", "Narrative cover title emphasizing contemporary lifestyle integration"],
    ["Heading", "Certified Materials Crafted for Generational Longevity", "", "", "", "", "Section Title", "Quality assurance headline for discerning procurement managers"],
    ["Heading", "Architectural Simplicity • Uncompromising Craft", "", "", "", "", "Section Title", "Design philosophy headline"],
    ["Tagline", "Design Purity • Certified Materials • Enduring Value", "", "", "", "", "Tagline", "Catalogue cover tagline"],
    ["Tagline", "The Benchmark of Contemporary Commercial Excellence", "", "", "", "", "Tagline", "Brand authority catchphrase"],
    ["Tagline", "Engineered for Today • Sustainable for Tomorrow", "", "", "", "", "Tagline", "Sustainability brand catchphrase"],
    ["Tagline", "Form Follows Purpose in Every Single Detail", "", "", "", "", "Tagline", "Design integrity catchphrase"],
    ["Tagline", "Elevating Daily Living Through Precision Craftsmanship", "", "", "", "", "Tagline", "Lifestyle excellence catchphrase"],
    ["Story", "The Philosophy of Minimalist Functionalism", "", "", "", "", "Brand Story", "We believe true luxury lies in restraint. By eliminating superfluous ornamentation, our designs celebrate honest materials and enduring structural integrity."],
    ["Story", "Certified Sustainable Ethical Supply Chains", "", "", "", "", "Sustainability Story", "Every component—from FSC-certified Nordic timber to bark-tanned leather—is ethically sourced with full traceability and carbon offset accountability."],
    ["Story", "Rigorous Engineering & Extreme Durability Testing", "", "", "", "", "Quality Story", "Before leaving our facility, products undergo rigorous stress testing, thermal cycling, and drop impact evaluations to ensure a lifetime of service."],
    ["Story", "The Harmony of Artisanship and Modern Technology", "", "", "", "", "Craft Story", "We unite five-axis CNC robotic precision with hand-rubbed oil finishes and saddle stitching, preserving human touch in a high-tech era."],
    ["Story", "A Global Footprint with Local Environmental Conscience", "", "", "", "", "Global Story", "Designed for modern living spaces worldwide, our zero-plastic packaging utilizes recycled unbleached kraft paper and plant-based vegetable inks."],
    ["Highlight", "Engineered using certified sustainable materials adhering to strict FSC, OEKO-TEX, and RoHS global norms", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Tested for heavy commercial and residential durability with a multi-year warranty commitment", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Minimalist Scandinavian-inspired aesthetics designed to integrate seamlessly across modern interiors", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "100% plastic-free biodegradable retail packaging printed with non-toxic vegetable inks", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
    ["Highlight", "Direct manufacturer warranty with dedicated enterprise customer support and supply chain transparency", "", "", "", "", "Feature Highlight", "Key selling bullet point"]
]

# Map of all 25 files
all_sheets = {
    # Garlic (5)
    "01_Garlic_Specialty_Sheet1_Export_Jumbo_Catalogue.csv": (PROD_HEADERS, garlic_sheet1),
    "01_Garlic_Specialty_Sheet2_Mandi_Wholesale_Catalogue.csv": (PROD_HEADERS, garlic_sheet2),
    "01_Garlic_Specialty_Sheet3_Processing_Dehydration_Catalogue.csv": (PROD_HEADERS, garlic_sheet3),
    "01_Garlic_Specialty_Sheet4_Retail_ValuePacks_Catalogue.csv": (PROD_HEADERS, garlic_sheet4),
    "01_Garlic_Specialty_Sheet5_DataBank_Specifications.csv": (DATABANK_HEADERS, garlic_sheet5),

    # Kota Stone (5)
    "02_Kota_Stone_Sheet1_Mirror_Polished_Blue_Catalogue.csv": (PROD_HEADERS, kotastone_sheet1),
    "02_Kota_Stone_Sheet2_Honed_Satin_Green_Catalogue.csv": (PROD_HEADERS, kotastone_sheet2),
    "02_Kota_Stone_Sheet3_Rough_Split_Paving_Catalogue.csv": (PROD_HEADERS, kotastone_sheet3),
    "02_Kota_Stone_Sheet4_Yellow_Brown_Heritage_Catalogue.csv": (PROD_HEADERS, kotastone_sheet4),
    "02_Kota_Stone_Sheet5_DataBank_Specifications.csv": (DATABANK_HEADERS, kotastone_sheet5),

    # Sandstone (5)
    "03_Sandstone_Sheet1_Architectural_Facade_Catalogue.csv": (PROD_HEADERS, sandstone_sheet1),
    "03_Sandstone_Sheet2_Imperial_Agra_Red_Catalogue.csv": (PROD_HEADERS, sandstone_sheet2),
    "03_Sandstone_Sheet3_Outdoor_Landscape_Paving_Catalogue.csv": (PROD_HEADERS, sandstone_sheet3),
    "03_Sandstone_Sheet4_Hand_Carved_Jali_Mandir_Craft_Catalogue.csv": (PROD_HEADERS, sandstone_sheet4),
    "03_Sandstone_Sheet5_DataBank_Specifications.csv": (DATABANK_HEADERS, sandstone_sheet5),

    # Kota Doria (5)
    "04_Kota_Doria_Sheet1_Royal_Gold_Zari_Bridal_Catalogue.csv": (PROD_HEADERS, kotadoria_sheet1),
    "04_Kota_Doria_Sheet2_HandBlock_Sanganeri_Catalogue.csv": (PROD_HEADERS, kotadoria_sheet2),
    "04_Kota_Doria_Sheet3_Silk_Tissue_Dupattas_Catalogue.csv": (PROD_HEADERS, kotadoria_sheet3),
    "04_Kota_Doria_Sheet4_Unstitched_Salwar_Suits_Catalogue.csv": (PROD_HEADERS, kotadoria_sheet4),
    "04_Kota_Doria_Sheet5_DataBank_Specifications.csv": (DATABANK_HEADERS, kotadoria_sheet5),

    # General Enterprise (5)
    "05_General_Enterprise_Sheet1_Smart_Electronics_Catalogue.csv": (PROD_HEADERS, general_sheet1),
    "05_General_Enterprise_Sheet2_Modern_Furniture_Catalogue.csv": (PROD_HEADERS, general_sheet2),
    "05_General_Enterprise_Sheet3_Organic_Cosmetics_Catalogue.csv": (PROD_HEADERS, general_sheet3),
    "05_General_Enterprise_Sheet4_Luxury_Apparel_Catalogue.csv": (PROD_HEADERS, general_sheet4),
    "05_General_Enterprise_Sheet5_DataBank_Specifications.csv": (DATABANK_HEADERS, general_sheet5),
}

# Write files to both locations
count = 0
for filename, (headers, rows) in all_sheets.items():
    p1 = os.path.join(OUT_DIR_ROOT, filename)
    p2 = os.path.join(OUT_DIR_CLIENT, filename)
    
    for p in (p1, p2):
        with open(p, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)
    count += 1
    print(f"Generated ({count}/25): {filename}")

print(f"\nSuccessfully generated all {count} sample sheets in {OUT_DIR_ROOT} and {OUT_DIR_CLIENT}!")

import os
import shutil
import csv

BASE_SAMPLE_DIR = r"c:\Users\DELL\Desktop\catlouge builder\sample_sheets"
CLIENT_SAMPLE_DIR = r"c:\Users\DELL\Desktop\catlouge builder\ecommerce-product-catalog-main\client\public\sample_sheets"

DATABANK_SUBDIR_NAME = "databank_sheets"
PRODUCTS_SUBDIR_NAME = "product_catalogue_sheets"

# Ensure directories exist
for base in [BASE_SAMPLE_DIR, CLIENT_SAMPLE_DIR]:
    os.makedirs(os.path.join(base, DATABANK_SUBDIR_NAME), exist_ok=True)
    os.makedirs(os.path.join(base, PRODUCTS_SUBDIR_NAME), exist_ok=True)

# 1. Copy all existing DataBank and Product sheets to their dedicated separated folders
for filename in os.listdir(BASE_SAMPLE_DIR):
    src_file = os.path.join(BASE_SAMPLE_DIR, filename)
    if not os.path.isfile(src_file) or not filename.endswith(".csv"):
        continue

    is_databank = "databank" in filename.lower()
    is_catalogue = "catalogue" in filename.lower() or "products" in filename.lower()

    if is_databank:
        target_dir = os.path.join(BASE_SAMPLE_DIR, DATABANK_SUBDIR_NAME)
        shutil.copy2(src_file, os.path.join(target_dir, filename))
        target_client = os.path.join(CLIENT_SAMPLE_DIR, DATABANK_SUBDIR_NAME)
        shutil.copy2(src_file, os.path.join(target_client, filename))
        print(f"Copied to DataBank folder: {filename}")
    elif is_catalogue:
        target_dir = os.path.join(BASE_SAMPLE_DIR, PRODUCTS_SUBDIR_NAME)
        shutil.copy2(src_file, os.path.join(target_dir, filename))
        target_client = os.path.join(CLIENT_SAMPLE_DIR, PRODUCTS_SUBDIR_NAME)
        shutil.copy2(src_file, os.path.join(target_client, filename))
        print(f"Copied to Product Catalogue folder: {filename}")

# 2. Now, create clean, specialized separated section DataBank sheets for each category
# This allows users to import or manage specific DataBank sections independently:
# - Sheet 1: Produce Grading & Mandi Selling Rates
# - Sheet 2: Dimensions & Caliber Sizing
# - Sheet 3: Surface Finishes & Skin Standards
# - Sheet 4: Cultivars, Materials & Quality Standards
# - Sheet 5: Commercial Applications & Uses
# - Sheet 6: Catalogue Headlines, Taglines, Stories & Feature Highlights

HEADERS = [
    "Category Section",
    "Specification / Item Title",
    "Short Tag (Button)",
    "Selling Rate (₹)",
    "MRP (₹)",
    "Price Range",
    "Sub-Group / Type",
    "Detailed Description & Marketing Notes"
]

CATEGORY_MODULAR_DATABANKS = {
    "01_Garlic": {
        "prefix": "01_Garlic_DataBank",
        "sections": {
            "01_Produce_Grading_And_Mandi_Rates": [
                ["Rate Preset", "50 - 65 mm (Grade A+ Large Bulbs)", "50-65mm A+", "220", "280", "₹200 – ₹260 / kg", "Grading Preset", "Primary export-grade bulb caliber with large uniform cloves"],
                ["Rate Preset", "40 - 50 mm (Grade A Medium Bulbs)", "40-50mm A", "180", "230", "₹160 – ₹210 / kg", "Grading Preset", "Standard commercial grade for retail packs and culinary use"],
                ["Rate Preset", "30 - 40 mm (Grade B Small Bulbs)", "30-40mm B", "140", "180", "₹120 – ₹160 / kg", "Grading Preset", "Economy processing caliber ideal for paste, flake, and powder dehydration"],
                ["Rate Preset", "Special Large Bulb (> 65 mm Extra Jumbo)", ">65mm Jumbo", "260", "330", "₹240 – ₹310 / kg", "Grading Preset", "Ultra-premium exhibition jumbo grade for selective export consignments"],
                ["Rate Preset", "Single Clove Medicinal Garlic (Ek-Pothi)", "Ek-Pothi 1x", "580", "750", "₹520 – ₹680 / kg", "Grading Preset", "Single unparted bulb prized for maximum allicin concentration"],
            ],
            "02_Bulb_Calibers_And_Dimensions": [
                ["Size", "50 - 65 mm (Grade A+ Large)", "50-65mm A+", "", "", "", "Sizing", "Bulb caliber 50-65 mm"],
                ["Size", "40 - 50 mm (Grade A Medium)", "40-50mm A", "", "", "", "Sizing", "Bulb caliber 40-50 mm"],
                ["Size", "30 - 40 mm (Grade B Goli/Small)", "30-40mm B", "", "", "", "Sizing", "Bulb caliber 30-40 mm"],
                ["Size", "Special Extra Jumbo (> 65 mm)", ">65mm Jumbo", "", "", "", "Sizing", "Bulb caliber > 65 mm"],
                ["Size", "Single Clove Pearl (20 - 30 mm)", "20-30mm Pearl", "", "", "", "Sizing", "Bulb caliber 20-30 mm"],
            ],
            "03_Curing_Standards_And_Skin_Finishes": [
                ["Finish", "Sun-Cured Export Clean White Skin", "Sun-Cured White", "", "", "", "Finish", "100% naturally solar-cured with intact outer protective sheath"],
                ["Finish", "Natural Pinkish-White Clove Skin", "Pinkish-White", "", "", "", "Finish", "High bioactive pigment with traditional farm finish"],
                ["Finish", "Fully Root-Trimmed & Stem-Dressed", "Stem-Dressed", "", "", "", "Finish", "Machine-dressed with clean-cut roots and uniform stem trimming"],
                ["Finish", "Peeled Whole Cloves (Vacuum Nitrogen Pack)", "Peeled Clean", "", "", "", "Finish", "Skinless whole cloves packed with zero preservatives"],
                ["Finish", "Aerated Red Mesh Packaging Finish", "Mesh Pack", "", "", "", "Finish", "Breathable export mesh bags allowing continuous airflow"],
            ],
            "04_Cultivars_And_Agro_Quality_Standards": [
                ["Material", "100% Organically Grown Malwa Garlic", "Organically Grown", "", "", "", "Cultivar", "Organically cultivated in high-mineral black basalt soil"],
                ["Material", "Moisture < 65%, High Natural Allicin Content", "Moisture <65%", "", "", "", "Agro Standard", "Laboratory verified moisture content below 65% for long transit life"],
                ["Material", "Desi Traditional Variety (Heavy Pungency)", "Desi Traditional", "", "", "", "Cultivar", "Pure indigenous seedline with concentrated essential oils"],
                ["Material", "Heavy Dry-Matter Content (> 35% Solids)", "Solids >35%", "", "", "", "Agro Standard", "Optimized solids content yielding higher recovery during dehydration"],
                ["Material", "GAP & HACCP Export Certified Farm Lot", "GAP Certified", "", "", "", "Certification", "Certified agricultural practices adhering to global food safety norms"],
            ],
            "05_Commercial_Applications_And_Uses": [
                ["Application", "Commercial Culinary & Food Processing", "Culinary & Processing", "", "", "", "Application", "Ideal for hotels, packaged foods, and seasoning mixes"],
                ["Application", "Bulk Mandi Wholesale & Export Consignments", "Export Wholesale", "", "", "", "Application", "Sea-freight and reefer container export certified"],
                ["Application", "Industrial Garlic Paste, Puree & Extract", "Industrial Puree", "", "", "", "Application", "High wet-mill recovery for ready-to-cook food brands"],
                ["Application", "Hot-Air Garlic Flake & Powder Dehydration", "Dehydration Flakes", "", "", "", "Application", "Dense dry matter producing bright white dehydrated flakes"],
                ["Application", "Supermarket Modern Trade Retail Packs", "Retail Consumer", "", "", "", "Application", "Barcode-ready consumer net bags for grocery chains"],
            ],
            "06_Catalogue_Headlines_Taglines_And_Stories": [
                ["Heading", "Malwa Sun-Cured Pure Desi White Garlic", "", "", "", "", "Cover / Title", "Signature hero title for catalogue covers"],
                ["Heading", "Export Grade Bulb Caliber & Mandi Sorting", "", "", "", "", "Section Title", "Section headline for sorting standards"],
                ["Tagline", "High-Allicin Pungency • Farm-Fresh Solar Cured • Export Certified", "", "", "", "", "Tagline", "Catalogue banner tagline"],
                ["Story", "Malwa Black Basalt Soil & Bioactive Allicin", "", "", "", "", "Harvest Story", "Our garlic is harvested across the mineral-rich Malwa plateau, cured under direct sun to preserve its high bioactive allicin concentration."],
                ["Highlight", "Certified high natural allicin concentration (> 4.5 mg/g) delivering unmatched therapeutic pungency", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
                ["Highlight", "Solar cured under direct sun with tight protective sheaths for verified transit shelf life of 90+ days", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
            ]
        }
    },
    "02_Kota_Stone": {
        "prefix": "02_Kota_Stone_DataBank",
        "sections": {
            "01_Thickness_And_Slab_Selling_Rates": [
                ["Rate Preset", "18 - 20 mm Commercial Calibrated Slab", "18-20mm Slab", "34", "45", "₹30 – ₹42 / sq.ft", "Quarry Preset", "Standard commercial thickness for residential and light commercial flooring"],
                ["Rate Preset", "25 mm Heavy Duty Industrial Slab", "25mm Industrial", "46", "60", "₹42 – ₹55 / sq.ft", "Quarry Preset", "High compressive strength for factory floors, railway stations, and schools"],
                ["Rate Preset", "30 mm Ramp & Driveway Rough Paver", "30mm Paver", "58", "75", "₹52 – ₹70 / sq.ft", "Quarry Preset", "Extra heavy load-bearing caliber for vehicular parking ramps and pathways"],
                ["Rate Preset", "12 mm Calibrated Thin Cladding Tile", "12mm Cladding", "68", "88", "₹60 – ₹82 / sq.ft", "Quarry Preset", "Lightweight machine-cut tiles for internal and external wall lining"],
                ["Rate Preset", "40 mm Monolithic Step Tread / Coping", "40mm Coping", "85", "110", "₹75 – ₹105 / sq.ft", "Quarry Preset", "Solid single-piece stone for staircase steps and boundary coping"],
            ],
            "02_Dimensions_And_Sizing_Presets": [
                ["Size", "2 ft × 2 ft (600 × 600 mm)", "2x2 ft", "", "", "", "Standard Tile", "Most popular format for seamless interior flooring"],
                ["Size", "2 ft × 1.5 ft (600 × 450 mm)", "2x1.5 ft", "", "", "", "Commercial Tile", "Economical institutional format for hospitals and colleges"],
                ["Size", "4 ft × 2 ft (1200 × 600 mm) Large Slab", "4x2 ft", "", "", "", "Jumbo Slab", "Modern expansive slab format with minimal joint lines"],
                ["Size", "1 ft × 1 ft (300 × 300 mm) Ramp Paver", "1x1 ft", "", "", "", "Paver Tile", "Compact tile size optimized for outdoor anti-skid slopes"],
                ["Size", "Random Cut Historic Courtyard Flagstones", "Random Flags", "", "", "", "Rustic Format", "Irregular natural-split flags for garden walkways and courtyards"],
            ],
            "03_Surface_Finishes_And_Treatments": [
                ["Finish", "Mirror Polished Blue Gloss", "Mirror Polish", "", "", "", "High Gloss", "Multi-stage diamond abrasive mirror finish showing deep blue-green hues"],
                ["Finish", "Honed Velvet Matte Satin", "Honed Matte", "", "", "", "Smooth Matte", "Silk-touch zero-glare finish popular in contemporary architecture"],
                ["Finish", "Natural Split Cleft Texture", "Natural Split", "", "", "", "Rustic Texture", "Original quarry split surface providing superior natural non-slip grip"],
                ["Finish", "Bush-Hammered Anti-Skid Ramp", "Bush-Hammered", "", "", "", "Textured Safety", "Mechanical crater texture ideal for wet areas, pool surrounds, and driveways"],
                ["Finish", "Antique Brushed Leathered Finish", "Leathered", "", "", "", "Tactile Antique", "Soft wavy relief with rounded micro-edges resembling aged castle stone"],
            ],
            "04_Rock_Formations_And_Agro_Cultivars": [
                ["Material", "Fine-Grained Calcareous Limestone", "Fine Limestone", "", "", "", "Petrography", "Natural non-porous sedimentary limestone quarried from the Suket formation"],
                ["Material", "Low Water Absorption < 0.25% Benchmark", "Water Abs <0.25%", "", "", "", "Durability Standard", "Impermeable crystalline structure resistant to stains and water damage"],
                ["Material", "High Compressive Strength (> 180 MPa)", "Strength >180MPa", "", "", "", "Structural Grade", "Certified to withstand heavy pedestrian and industrial forklift traffic"],
                ["Material", "100% Naturally Cool Thermal Dissipation", "Thermal Comfort", "", "", "", "Thermal Standard", "Maintains cold floor temperature during hot Indian summers"],
                ["Material", "Naturally Acid-Resistant Crystalline Core", "Acid Resistant", "", "", "", "Chemical Standard", "High mineral density offering excellent resistance to weathering"],
            ],
            "05_Commercial_Applications_And_Uses": [
                ["Application", "Hospital & Diagnostic Centre Corridors", "Healthcare", "", "", "", "Application", "Hygienic, chemical-resistant flooring that withstands sterile washdowns"],
                ["Application", "Industrial Warehousing & Workshop Ramps", "Industrial", "", "", "", "Application", "Withstands heavy vehicular point loads without chipping or dusting"],
                ["Application", "Heritage Haveli Courtyards & Garden Paths", "Heritage", "", "", "", "Application", "Authentic historical ambiance that patinates gracefully with age"],
                ["Application", "High-Footfall Railway & Metro Stations", "Transit Hubs", "", "", "", "Application", "Decade-long wear resistance requiring zero chemical re-sealing"],
                ["Application", "Luxury Swimming Pool Decking & Coping", "Poolside", "", "", "", "Application", "Natural thermal cooling and slip resistance in barefoot areas"],
            ],
            "06_Catalogue_Headlines_Taglines_And_Stories": [
                ["Heading", "Authentic Natural Kota Stone Slabs & Tiles", "", "", "", "", "Cover / Title", "Primary hero title for stone catalogue covers"],
                ["Heading", "Quarry Direct High-Density Calcareous Limestone", "", "", "", "", "Section Title", "Technical specification headline"],
                ["Tagline", "Naturally Cool Underfoot • Non-Porous Density • Century-Grade Durability", "", "", "", "", "Tagline", "Signature stone banner tagline"],
                ["Story", "The Suket Geological Formation of Hadoti", "", "", "", "", "Quarry Heritage", "Quarried from the dense Suket sedimentary beds of Rajasthan, Kota Stone represents millions of years of mineral compaction."],
                ["Highlight", "Certified water absorption under 0.25% preventing algae, efflorescence, and moisture penetration", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
                ["Highlight", "High density thermal dissipation keeps interior spaces naturally cool during extreme summers", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
            ]
        }
    },
    "03_Sandstone": {
        "prefix": "03_Sandstone_DataBank",
        "sections": {
            "01_Thickness_And_Sawn_Rates": [
                ["Rate Preset", "20 mm Calibrated Architectural Slab", "20mm Sawn", "65", "85", "₹58 – ₹78 / sq.ft", "Quarry Preset", "Dimensionally calibrated for contemporary ventilated facade panels"],
                ["Rate Preset", "30 mm Heavy Outdoor Patio Slab", "30mm Patio", "82", "110", "₹75 – ₹98 / sq.ft", "Quarry Preset", "All-weather frost-resistant paving for European and Indian exterior projects"],
                ["Rate Preset", "50 mm Monolithic Coping & Kerbstone", "50mm Kerb", "125", "165", "₹110 – ₹150 / sq.ft", "Quarry Preset", "Heavy load border stone for highways, flower beds, and pool margins"],
                ["Rate Preset", "75 mm Pierced Jali Screen Panel", "75mm Jali", "350", "480", "₹320 – ₹440 / sq.ft", "Artisan Preset", "Hand-carved architectural lattice for solar shading and heritage aesthetics"],
                ["Rate Preset", "100 mm Structural Ashlar Wall Block", "100mm Ashlar", "180", "240", "₹160 – ₹220 / sq.ft", "Quarry Preset", "Load-bearing sandstone blocks for fortress-style heritage masonry"],
            ],
            "02_Dimensions_And_Sizing_Presets": [
                ["Size", "600 × 600 mm (2 × 2 ft) Calibrated Tile", "600x600 mm", "", "", "", "Standard Tile", "Modern square paving and wall cladding format"],
                ["Size", "900 × 600 mm (3 × 2 ft) Large Patio Slab", "900x600 mm", "", "", "", "Patio Slab", "Contemporary British & Continental outdoor landscaping size"],
                ["Size", "1200 × 600 mm (4 × 2 ft) Architectural Panel", "1200x600 mm", "", "", "", "Facade Panel", "Expansive facade format highlighting continuous natural stone grain"],
                ["Size", "100 × 100 × 50 mm Tumbled Cobbles", "100x100 Cobble", "", "", "", "Cobblestone", "Antique cobblestone setts for driveways and curved landscape borders"],
                ["Size", "2000 × 300 × 50 mm Monolithic Step Tread", "2000x300 Step", "", "", "", "Step Tread", "Single continuous bullnosed stone for monumental temple staircases"],
            ],
            "03_Surface_Finishes_And_Treatments": [
                ["Finish", "Six Sides Sawn Clean Cut (Honed)", "Sawn Honed", "", "", "", "Smooth Sawn", "Precision diamond saw cut with ultra-smooth velvety touch"],
                ["Finish", "Shotblasted / Sandblasted Velvet Texture", "Sandblasted", "", "", "", "Textured Matte", "Uniformly textured surface providing enhanced slip resistance and softer color"],
                ["Finish", "Hand-Chiseled Cleft Rockface", "Rockface", "", "", "", "Rustic Relief", "Hand-dressed stone surface displaying high-relief quarry clefting"],
                ["Finish", "Flamed Thermal Textured Anti-Slip", "Flamed Thermal", "", "", "", "Thermal Treated", "High-temperature flame textured surface ideal for wet pool surrounds"],
                ["Finish", "Hand-Carved Pierced Lattice (Jali Work)", "Artisan Jali", "", "", "", "Filigree Craft", "Master artisan filigree carving allowing breeze and dappled sunlight"],
            ],
            "04_Rock_Formations_And_Agro_Cultivars": [
                ["Material", "Dholpur Beige Siliceous Quartzitic Sandstone", "Dholpur Beige", "", "", "", "Petrography", "Fine quartz grains bonded with silica, renowned for monumental durability"],
                ["Material", "Agra Imperial Red Ferruginous Sandstone", "Agra Red", "", "", "", "Petrography", "Iron-oxide enriched quartz sandstone famously utilized in Mughal monuments"],
                ["Material", "Autumn Brown Multi-Tonal Quartzite", "Autumn Brown", "", "", "", "Petrography", "Warm golden-brown natural tones with rich mineral variations"],
                ["Material", "Zero Salt & Frost Spalling Tolerance", "Frost Resistant", "", "", "", "Durability Standard", "Tested to withstand repeated freeze-thaw cycles without surface flaking"],
                ["Material", "High Thermal Insulation & Acoustic Barrier", "Acoustic Insulation", "", "", "", "Building Standard", "Dense sandstone matrix insulating building interiors against solar radiation"],
            ],
            "05_Commercial_Applications_And_Uses": [
                ["Application", "Heritage Hotel & Resort Wall Facades", "Hospitality", "", "", "", "Application", "Grand palace facades and luxury exterior wall architecture"],
                ["Application", "Traditional Temple & Mandir Construction", "Sacred Architecture", "", "", "", "Application", "Carved sanctum sanctorum pillars, shikhars, and ceremonial gateways"],
                ["Application", "European Patio Landscaping & Garden Terraces", "Landscape Patios", "", "", "", "Application", "CE-marked paving slabs for private gardens and public plazas"],
                ["Application", "Ventilated Rainscreen Exterior Cladding", "Modern Facade", "", "", "", "Application", "Engineered lightweight stone panels on concealed bracket framing"],
                ["Application", "Public Monumental Steps & Kerbing", "Public Works", "", "", "", "Application", "Monolithic edge restraints and grand steps for institutional campuses"],
            ],
            "06_Catalogue_Headlines_Taglines_And_Stories": [
                ["Heading", "Rajasthan Architectural Sandstone & Carved Jalis", "", "", "", "", "Cover / Title", "Catalogue hero cover title for natural sandstone"],
                ["Heading", "Precision Sawn & Hand-Chiseled Heritage Masonry", "", "", "", "", "Section Title", "Craftsmanship feature headline"],
                ["Tagline", "Carved from History • Weather-Defying Durability • Timeless Warmth", "", "", "", "", "Tagline", "Hero catalogue banner tagline"],
                ["Story", "The Stone of Fortresses, Palaces and Temples", "", "", "", "", "Heritage Story", "From the Red Fort of Delhi to the historic havelis of Bundi, Rajasthan sandstone has anchored India's architectural majesty for over 800 years."],
                ["Highlight", "100% natural quartzitic composition certified frost-proof down to -20°C for global export", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
                ["Highlight", "Hand-crafted by fourth-generation stone carvers maintaining royal court architectural traditions", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
            ]
        }
    },
    "04_Kota_Doria": {
        "prefix": "04_Kota_Doria_DataBank",
        "sections": {
            "01_Weave_Counts_And_Selling_Rates": [
                ["Rate Preset", "Pure Silk Zari Border Festive Saree", "Silk Zari Saree", "4800", "6500", "₹4,200 – ₹6,000", "Handloom Preset", "Authentic 300-khat count silk-cotton body with real metallic zari border"],
                ["Rate Preset", "Hand-Block Sanganeri Printed Cotton Saree", "Block Print Saree", "2200", "2950", "₹1,800 – ₹2,600", "Handloom Preset", "Natural vegetable dye hand-block prints on lightweight pure cotton doria"],
                ["Rate Preset", "Gossamer Silk Tissue Dupatta with Zari Pallu", "Zari Dupatta", "1650", "2200", "₹1,400 – ₹1,950", "Handloom Preset", "Feather-light stole with geometric khat grid and fine tasselled edges"],
                ["Rate Preset", "Unstitched 3-Piece Salwar Suit Fabric Set", "3-Pc Suit Fabric", "3200", "4200", "₹2,800 – ₹3,800", "Handloom Preset", "Matching doria kurta fabric (2.5m), cotton bottom (2.5m), and zari dupatta"],
                ["Rate Preset", "Ultra-Luxury Bridal Tissue Gold Buti Saree", "Bridal Gold Buti", "8500", "11500", "₹7,800 – ₹10,500", "Handloom Preset", "Intricate gold zari butis hand-woven into every alternating square khat"],
            ],
            "02_Dimensions_And_Sizing_Presets": [
                ["Size", "6.5 Metres (Full Saree with Unstitched Blouse Piece)", "6.5m Saree", "", "", "", "Saree Dimension", "Standard luxury drape length including 80cm unstitched blouse piece"],
                ["Size", "2.5 Metres × 36 Inches (Dupatta / Stole)", "2.5m Dupatta", "", "", "", "Dupatta Dimension", "Traditional width providing airy drape over kurtas and lehengas"],
                ["Size", "Kurta 2.5m • Bottom 2.5m • Dupatta 2.5m (3-Piece Set)", "3-Piece Suit Set", "", "", "", "Suit Dimensions", "Generous fabric lengths suitable for tailoring custom silhouettes"],
                ["Size", "5.5 Metres (Traditional Drape without Blouse)", "5.5m Drape", "", "", "", "Saree Dimension", "Classic lightweight drape format popular in summer collections"],
                ["Size", "Running Meter Fabric by Width 44 Inches", "Running Fabric", "", "", "", "Fabric by Yardage", "Continuous yardage for bespoke tunics, overlays, and summer jackets"],
            ],
            "03_Surface_Finishes_And_Zari_Treatments": [
                ["Finish", "Pure Metallic Gold Zari Border (Tested Zari)", "Gold Zari", "", "", "", "Zari Finish", "Micro-thin metallic wire warp weaving delivering royal wedding sheen"],
                ["Finish", "Muted Antique Silver Zari (Oxidized Finish)", "Silver Zari", "", "", "", "Zari Finish", "Understated silver shimmer popular for daytime formal gatherings"],
                ["Finish", "Artisan Hand-Block Print with Herbal Dyes", "Hand-Block Print", "", "", "", "Textile Art", "Hand-stamped teak wood block patterns using madder, indigo, and turmeric"],
                ["Finish", "Hand-Tied Traditional Leheriya Wave Tie-Dye", "Leheriya Waves", "", "", "", "Tie-Dye Craft", "Dynamic diagonal festive ripple patterns created by master tie-dyers"],
                ["Finish", "Hand-Crafted Gota Patti Applique Borders", "Gota Patti", "", "", "", "Embellishment", "Traditional Rajasthani ribbon work stitched along the outer border"],
            ],
            "04_Yarn_Compositions_And_Handloom_Grades": [
                ["Material", "Authentic Pit-Loom Khat Weave (Cotton Warp & Silk Weft)", "Cotton-Silk Khat", "", "", "", "GI Certified Craft", "Distinctive square check pattern formed by interlacing fine cotton and silk"],
                ["Material", "100% Combed Mercerized Egyptian Cotton (100s Count)", "100s Combed Cotton", "", "", "", "Yarn Standard", "Ultra-fine yarn count ensuring gossamer lightness and high breathability"],
                ["Material", "Mulberry Silk Filaments (20/22 Denier)", "Mulberry Silk", "", "", "", "Yarn Standard", "High-luster silk imparting structural strength and fluid evening drape"],
                ["Material", "Natural Vegetable Indigo & Plant-Based Pigments", "Organic Dyes", "", "", "", "Eco Standard", "Skin-friendly natural dyes free from carcinogenic azo compounds"],
                ["Material", "Geographical Indication (GI) Registered Craft", "GI Certified", "", "", "", "Heritage Guarantee", "Officially authenticated to the traditional handloom weavers of Kaithun"],
            ],
            "05_Commercial_Applications_And_Uses": [
                ["Application", "Royal Indian Weddings & Festive Occasions", "Festive / Bridal", "", "", "", "Application", "Opulent yet breathable evening drapes for warm-climate celebrations"],
                ["Application", "High-End Designer Summer Ethnic Collections", "Designer Pret", "", "", "", "Application", "Celebrated by leading Indian couturiers for contemporary summer drapes"],
                ["Application", "Boutique Retail Handloom Showrooms", "Luxury Retail", "", "", "", "Application", "Authenticated GI handloom inventory for premium textile boutiques"],
                ["Application", "Global Heritage Craft & Textile Exports", "Handicraft Export", "", "", "", "Application", "Showcases traditional Indian weaving artistry across international fashion fairs"],
                ["Application", "Everyday Elegant Corporate Summer Dressing", "Corporate Chic", "", "", "", "Application", "Zero-weight comfort for all-day office elegance during hot humid months"],
            ],
            "06_Catalogue_Headlines_Taglines_And_Stories": [
                ["Heading", "Authentic GI-Certified Hand-Woven Kota Doria", "", "", "", "", "Cover / Title", "Signature hero cover title for handloom catalogue"],
                ["Heading", "The Gossamer Khat Weave of Kaithun Master Weavers", "", "", "", "", "Section Title", "Artisan heritage headline"],
                ["Tagline", "Light as Morning Breeze • Royal Gold Zari • 100% Pit-Loom Woven", "", "", "", "", "Tagline", "Catalogue banner tagline"],
                ["Story", "The Centuries-Old Pit-Looms of Kaithun", "", "", "", "", "Artisan Story", "In the ancient weaving hamlets of Kaithun near Kota, master weaver families have guarded the secret of the 'khat' grid weave since the seventeenth century."],
                ["Highlight", "Certified Geographical Indication (GI) registered authentic handloom craft from Kaithun", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
                ["Highlight", "Unique square 'khat' grid structure provides natural thermal airflow and zero-gravity drape", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
            ]
        }
    },
    "05_General_Enterprise": {
        "prefix": "05_General_Enterprise_DataBank",
        "sections": {
            "01_Commercial_Tiers_And_Rates": [
                ["Rate Preset", "Signature Flagship Tier Model", "Flagship Tier", "4500", "5999", "₹4,000 – ₹5,500", "Product Preset", "Highest specification SKU with aerospace materials and active warranty"],
                ["Rate Preset", "Enterprise Benchmark Edition", "Enterprise Ed.", "2800", "3650", "₹2,500 – ₹3,200", "Product Preset", "Standard high-performance volume SKU optimized for commercial trade"],
                ["Rate Preset", "Essential Core Baseline Model", "Essential Core", "1450", "1900", "₹1,200 – ₹1,650", "Product Preset", "Cost-engineered entry SKU delivering uncompromised quality benchmarks"],
                ["Rate Preset", "Limited Masterpiece Collector Pack", "Collector Pack", "8900", "11900", "₹8,000 – ₹10,500", "Product Preset", "Hand-finished limited run with numbered authentication certificate"],
                ["Rate Preset", "Professional Multi-Unit Fleet Bundle", "Fleet Bundle", "18500", "24000", "₹16,500 – ₹22,000", "Product Preset", "Bulk enterprise volume packaging for commercial installations"],
            ],
            "02_Dimensions_And_Form_Factor_Presets": [
                ["Size", "Ultra-Compact Portable Form Factor", "Compact", "", "", "", "Dimensions", "Optimized small footprint designed for maximum transit mobility"],
                ["Size", "Mid-Size Ergonomic Commercial Standard", "Medium Standard", "", "", "", "Dimensions", "Engineered for universal hand and desk ergonomics"],
                ["Size", "Expanded Enterprise Professional Footprint", "Expanded Pro", "", "", "", "Dimensions", "Heavy-duty full dimension format for demanding production environments"],
                ["Size", "Modular Stackable Rack-Mount Dimension", "Modular Unit", "", "", "", "Dimensions", "Standardized modular dimensions supporting multi-unit expansion"],
                ["Size", "Custom Architectural Installation Footprint", "Custom Scale", "", "", "", "Dimensions", "Flexible footprint adapting to unique customer environment parameters"],
            ],
            "03_Surface_Finishes_And_Coatings": [
                ["Finish", "Anodized Aerospace Matte Satin", "Anodized Matte", "", "", "", "Surface Treatment", "Scratch-resistant electrochemical oxide layer with silky non-reflective sheen"],
                ["Finish", "High-Gloss Piano Lacquer Finish", "Piano Gloss", "", "", "", "Surface Treatment", "Hand-buffed mirror gloss finish adding luxury showroom depth"],
                ["Finish", "Tactile Bio-Polymer Soft-Touch Grip", "Soft-Touch", "", "", "", "Surface Treatment", "Velvety rubberized texture offering secure anti-slip ergonomics"],
                ["Finish", "Electroplated Champagne Gold Trim", "Champagne Gold", "", "", "", "Surface Treatment", "PVD corrosion-resistant metallic accent with warm champagne luster"],
                ["Finish", "Brushed Architectural Monolithic Alloy", "Brushed Metal", "", "", "", "Surface Treatment", "Linear grain brushed surface hiding fingerprints and micro-scratches"],
            ],
            "04_Material_Compositions_And_Standards": [
                ["Material", "100% Post-Consumer Recycled Aluminum Alloy", "Recycled Alloy", "", "", "", "Material Standard", "Structural rigidity matching virgin aluminum with 85% reduced carbon footprint"],
                ["Material", "Impact-Resistant Polycarbonate Composite", "Composite", "", "", "", "Material Standard", "Drop-tested high-tensile casing engineered to absorb heavy impacts"],
                ["Material", "Certified RoHS & CE Statutory Compliance", "RoHS Certified", "", "", "", "Regulatory Standard", "Strict compliance with hazardous substance bans and electromagnetic safety"],
                ["Material", "IP68 Dust & Continuous Water Immersion Rated", "IP68 Rated", "", "", "", "Ingress Protection", "Hermetically sealed enclosure protecting internal components against liquid damage"],
                ["Material", "Biodegradable Plant-Fiber Protective Shell", "Bio Shell", "", "", "", "Eco Standard", "Zero-plastic protective outer shell compostable under industrial conditions"],
            ],
            "05_Commercial_Applications_And_Uses": [
                ["Application", "Mission-Critical Enterprise Operations", "Enterprise", "", "", "", "Application", "24/7 continuous duty cycle reliability for commercial enterprises"],
                ["Application", "Executive Corporate Workspaces & Modern Living", "Modern Living", "", "", "", "Application", "Designed to elevate premium commercial and residential interiors"],
                ["Application", "Industrial Fleet Logistics & Field Deployments", "Field Logistics", "", "", "", "Application", "Built to endure vibration, temperature swings, and outdoor conditions"],
                ["Application", "Healthcare & Sterile Diagnostic Facilities", "Clinical / Health", "", "", "", "Application", "Non-porous wipeable surfaces compatible with hospital disinfectants"],
                ["Application", "Omni-Channel Consumer Retail Distribution", "Retail Chains", "", "", "", "Application", "Barcoded shelf-ready retail packaging for global department stores"],
            ],
            "06_Catalogue_Headlines_Taglines_And_Stories": [
                ["Heading", "Engineering Tomorrow's Industry Benchmarks", "", "", "", "", "Cover / Title", "Signature hero cover title for enterprise innovations"],
                ["Heading", "Precision Engineering • Certified Standards • Global Scale", "", "", "", "", "Section Title", "Corporate capability headline"],
                ["Tagline", "Designed for Excellence • Tested for Reliability • Trusted Globally", "", "", "", "", "Tagline", "Catalogue banner tagline"],
                ["Story", "The Pursuit of Uncompromising Precision", "", "", "", "", "Brand Story", "Founded on the conviction that industrial design should harmonize with human ergonomics, our products undergo rigorous stress testing."],
                ["Highlight", "Certified compliance with international ISO 9001 and ISO 14001 quality management benchmarks", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
                ["Highlight", "Backed by enterprise SLA replacement guarantee and direct factory engineering support", "", "", "", "", "Feature Highlight", "Key selling bullet point"],
            ]
        }
    }
}

# Write out all modular separated DataBank sheets
for cat_key, cat_data in CATEGORY_MODULAR_DATABANKS.items():
    prefix = cat_data["prefix"]
    for sec_slug, rows in cat_data["sections"].items():
        filename = f"{prefix}_{sec_slug}.csv"
        # Write to base sample_sheets/databank_sheets/
        for base_dest in [
            os.path.join(BASE_SAMPLE_DIR, DATABANK_SUBDIR_NAME),
            os.path.join(CLIENT_SAMPLE_DIR, DATABANK_SUBDIR_NAME)
        ]:
            filepath = os.path.join(base_dest, filename)
            with open(filepath, "w", encoding="utf-8-sig", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(HEADERS)
                for row in rows:
                    writer.writerow(row)
        print(f"Generated Separated DataBank Section Sheet: {filename}")

print("\nAll separated DataBank and Product Catalogue sheets organized successfully!")

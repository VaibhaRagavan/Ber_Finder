DATA_PATH= "/Users/vaibha/Desktop/BERPublicSearch/dataset/BERPublicsearch.txt"
BER_MIN= -50
BER_MAX= 1500
SEED= 47
SPLIT_SEED=45
REF_YEAR= 2026
NUM_FILL = ["NoStoreys", "NoOfChimneys", "NoOfFansAndVents"]
MODEL_DIR="/Users/vaibha/Desktop/BERPublicSearch/models"
WINDOW_VALUES=[1.5,1.7,2.0,2.2,3.1,4.8]
WINDOW_EDGES= [0, 1.6, 1.85, 2.15, 2.65, 3.95, 10]
ROOF_EDGES= [-0.01, 0.001, 0.31, 1.9, 10]
ROOF_VALUES= [0.0, 0.20, 0.40, 2.3]
WALL_EDGES=[-0.01,0.7,1.3,10]
WALL_VALUES=[0.45,1.1,1.78]
WALL_GROUP_MAP={
    "300mm Cavity": "Cavity",
    "425 mm Cavity Wall": "Cavity",
    "300mm Filled Cavity": "Filled Cavity",
    "425mm Filled Cavity": "Filled Cavity",
    "Timber Frame": "Timber Frame",
    "Stone": "Stone",
    "Concrete Hollow Block": "Hollow Block",
    "Solid Mass Concrete": "Solid Concrete/brick",
    "225mm Solid brick": "Solid Concrete/brick",
    "325mm Solid Brick": "Solid Concrete/brick",
    "Semi Exposed 215mm": "Semi Exposed",
    "Semi Exposed 100mm": "Semi Exposed",
    "Other": "Other",
    "Unknown": "Unknown"
}
FUEL_GROUP={
    "Anthracite": "Solid Fuel & Biomass",
    "Biodiesel from renewable sourc": "Renewable Source",
    "Bioethanol from renewable sour": "Renewable Source",
    "Bottled LPG": "LPG", 
    "Bulk LPG (propane or butane)": "LPG", 
    "Electricity": "Electricity", 
    "Electricity - Off-peak Night-R": "Electricity", 
    "Electricity - On-peak Night-Ra": "Electricity", 
    "Electricity - Standard Domesti": "Electricity", 
    "Heating Oil": "Heating oil", 
    "House Coal": "Solid Fuel & Biomass", 
    "Mains Gas": "Mains Gas", 
    "Manufactured Smokeless Fuel": "Solid Fuel & Biomass", 
    "Peat Briquettes": "Solid Fuel & Biomass", 
    "Sod Peat": "Solid Fuel & Biomass", 
    "Solid Multi-Fuel": "Solid Fuel & Biomass", 
    "Unknown": "Unknown", 
    "Wood Chips": "Solid Fuel & Biomass", 
    "Wood Logs": "Solid Fuel & Biomass", 
    "Wood Pellets (bulk supply for": "Solid Fuel & Biomass",
    "Wood Pellets (in bags for seco": "Solid Fuel & Biomass"
    }



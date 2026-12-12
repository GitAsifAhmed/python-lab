word_categories = {
    "Car Brands": (
        "mercedes", "toyota", "cadillac", "bugatti", "koenigsegg",
        "bentley", "pagani", "ferrari", "porsche", "lamborghini",
        "maserati", "mclaren", "astonmartin", "chevrolet", "ford",
        "honda", "nissan", "subaru", "mazda", "hyundai",
        "kia", "volkswagen", "audi", "bmw", "lexus",
        "acura", "infiniti", "jaguar", "landrover", "volvo",
        "tesla", "rivian", "lucid", "alfa", "rollsroyce"
    ),
    "Countries": (
        "bangladesh", "japan", "germany", "brazil", "canada",
        "australia", "norway", "switzerland", "argentina", "egypt",
        "morocco", "portugal", "spain", "italy", "france",
        "sweden", "finland", "iceland", "malaysia", "singapore",
        "thailand", "vietnam", "indonesia", "turkey", "greece",
        "mexico", "colombia", "peru", "chile", "nigeria",
        "kenya", "ethiopia", "newzealand", "ireland", "scotland"
    ),
    "Programming & Tech": (
        "python", "javascript", "typescript", "algorithm", "database",
        "compiler", "variable", "function", "iteration", "recursion",
        "dictionary", "boolean", "integer", "framework", "terminal",
        "repository", "debugging", "encryption", "bandwidth", "firewall",
        "protocol", "server", "frontend", "backend", "kubernetes",
        "docker", "linux", "windows", "hardware", "software",
        "processor", "memory", "graphics", "network", "cybersecurity"
    ),
    "Animals": (
        "elephant", "giraffe", "cheetah", "leopard", "panther",
        "crocodile", "alligator", "flamingo", "penguin", "albatross",
        "kangaroo", "platypus", "hedgehog", "porcupine", "armadillo",
        "chameleon", "komodo", "tarantula", "scorpion", "octopus",
        "dolphin", "narwhal", "manatee", "walrus", "rhinoceros",
        "hippopotamus", "orangutan", "chimpanzee", "gorilla", "meerkat"
    ),
    "Science & Space": (
        "asteroid", "nebula", "supernova", "galaxy", "constellation",
        "gravity", "telescope", "satellite", "eclipse", "atmosphere",
        "molecule", "electron", "neutron", "proton", "isotope",
        "catalyst", "reaction", "velocity", "momentum", "friction",
        "quantum", "relativity", "thermodynamics", "radiation", "magnetism",
        "evolution", "genetics", "chromosome", "organism", "ecosystem"
    )
}

all_words = tuple(
    word for category_words in word_categories.values() for word in category_words
)
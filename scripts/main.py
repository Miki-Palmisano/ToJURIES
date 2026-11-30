import to_juries as tj

# Forma la Giuria
judges = [
    tj.AzureOpenAI(deployment="gpt-6-astra", temperature=None)
]

# Definisci il prompt
prompt = tj.Prompt.default()

# Inizializzi le coppie
#data = tj.PairDataset.from_json("config.json")
data = tj.PairDataset.from_json("../data/pair.json")

# Imposta la giuria con i parametri
juries = tj.Evaluator(judges, prompt, labels=("PRE", "POST"), orders=("AB", "BA"), reps=1)

# Avvia la valutazione
run = juries.evaluate(data, out_dir="results", force=True) # crea la cartella con i JSON, token richiesti
res = run.stats() # opzionale: restituisce dettagli statistici sulle valutazioni, no token richiesti
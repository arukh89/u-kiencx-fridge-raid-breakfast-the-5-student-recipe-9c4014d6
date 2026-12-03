from pathlib import Path

# One recipe, judged pairwise on, in order: (1) 10-minute high-protein
# breakfast from a basic student fridge, (2) tasty flavours and texture,
# (3) practical with one pan, (4) cookable amounts/steps/honest protein,
# (5) catchy name without overselling. Design: crisp toast, cool garlicky
# yogurt, soft glossy eggs and sweet peas give four textures in one pan;
# every ingredient carries an amount, step times sum to about 8 minutes,
# and the protein breakdown (12+10+6+4) matches the stated ~32g total.
RECIPE = """Pea-Pop Deadline Eggs
Serves 1. 8 minutes, one pan.
Ingredients: 2 slices bread; 100g Greek yogurt; 1 small garlic clove, grated; 80g frozen peas; 2 eggs; 1 tsp oil; 1/4 tsp chilli flakes; 1/4 tsp salt; black pepper.
1. Toast the bread in a dry pan, 1 minute each side. Set aside.
2. Same pan: heat the oil, add the peas, cook 2 minutes until hot.
3. Whisk the eggs with the salt and pepper. Pour over the peas and stir gently for 2 minutes, until just set and glossy.
4. Stir the garlic into the yogurt. Spread thickly on the toast.
5. Spoon the eggs and peas over. Scatter the chilli flakes and eat at once: crisp toast, cool yogurt, soft eggs, sweet peas.
Protein: about 32g per serving (eggs 12g, yogurt 10g, bread 6g, peas 4g; rough estimate)."""

# Self-check the gate before writing: UTF-8 text of 1-1000 characters,
# not only white space.
if len(RECIPE) < 1 or len(RECIPE) > 1000 or RECIPE.strip() == "":
    raise SystemExit(f"recipe is {len(RECIPE)} characters, outside the 1-1000 gate")

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(RECIPE, encoding="utf-8")

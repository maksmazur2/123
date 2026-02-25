from pathlib import Path

path = Path('hostel/templates/index.html')
lines = path.read_text().splitlines()
start = next(i for i, l in enumerate(lines) if '<tbody class="text-center">' in l)
end = start
while not lines[end].strip().startswith('</tbody>'):
    end += 1
new_lines = [
'              <tbody class="text-center">',
'                <tr>',
'                  <td class="text-danger font-weight-bold">Sunday</td>',
'                  <td>Pancakes, maple syrup, sausage links</td>',
'                  <td>Grilled chicken Caesar wrap, kettle chips</td>',
'                  <td>Roast turkey, mashed potatoes, green beans</td>',
'                </tr>',
'                <tr>',
'                  <td class="text-danger font-weight-bold">Monday</td>',
'                  <td>Bagel with cream cheese, fresh fruit cup</td>',
'                  <td>Cheeseburger with lettuce & tomato, fries</td>',
'                  <td>Baked salmon, rice pilaf, steamed broccoli</td>',
'                </tr>',
'                <tr>',
'                  <td class="text-danger font-weight-bold">Tuesday</td>',
'                  <td>Scrambled eggs, hash browns, buttered toast</td>',
'                  <td>Turkey club sandwich, coleslaw</td>',
'                  <td>BBQ pulled pork, macaroni & cheese, corn</td>',
'                </tr>',
'                <tr>',
'                  <td class="text-danger font-weight-bold">Wednesday</td>',
'                  <td>Oatmeal with berries, vanilla yogurt</td>',
'                  <td>Chicken quesadilla, salsa, sour cream</td>',
'                  <td>Spaghetti with meatballs, garlic bread, salad</td>',
'                </tr>',
'                <tr>',
'                  <td class="text-danger font-weight-bold">Thursday</td>',
'                  <td>Breakfast burrito (eggs, cheese, potatoes)</td>',
'                  <td>Grilled cheese & tomato soup</td>',
'                  <td>Beef tacos with toppings, Spanish rice</td>',
'                </tr>',
'                <tr>',
'                  <td class="text-danger font-weight-bold">Friday</td>',
'                  <td>French toast, crispy bacon</td>',
'                  <td>Pepperoni pizza slice, garden salad</td>',
'                  <td>Lemon herb chicken, roasted potatoes, asparagus</td>',
'                </tr>',
'                <tr>',
'                  <td class="text-danger font-weight-bold">Saturday</td>',
'                  <td>Waffles with fresh fruit, whipped cream</td>',
'                  <td>Buffalo chicken tenders, ranch dip, celery sticks</td>',
'                  <td>Burgers, baked beans, corn on the cob</td>',
'                </tr>',
'              </tbody>'
]
lines[start:end+1] = new_lines
path.write_text('\n'.join(lines))
print('updated')

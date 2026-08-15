#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Generator for 200 Grade 5 History Questions
Generates 200 original Grade 5 History / Social Studies questions with answers in Q1: [question] / A1: [answer] format.
"""

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_TXT_FILE = os.path.join(BASE_DIR, "backend", "data", "curriculum", "elementary_k5", "grade5_history_200.txt")

def generate_200_g5_history():
    questions = []

    # 1. Native American Cultures (Q1 - Q20)
    g1 = [
        ("Which Native American group built large earthen mounds for ceremonies and burials in the American Southeast?", "The Mississippian culture"),
        ("What type of homes made of sun-dried clay bricks did the Pueblo people of the Southwest construct?", "Adobe homes"),
        ("Which multi-family wooden shelter was built by the Iroquois people in the Eastern Woodlands?", "Longhouses"),
        ("What animal was the primary source of food, clothing, and shelter for Native American tribes on the Great Plains?", "The American bison (buffalo)"),
        ("Which Native American tribe lived in the Arctic tundra and built temporary winter shelters out of packed snow called igloos?", "The Inuit"),
        ("What was the name of the written alphabet of 85 symbols created by Sequoyah for the Cherokee language?", "The Cherokee Syllabary"),
        ("Which Native American group built plank houses out of giant cedar trees in the Pacific Northwest?", "The Northwest Coast tribes (e.g., Tlingit and Haida)"),
        ("What was the name of the alliance formed by five Native American nations in New York to maintain peace and trade?", "The Iroquois Confederacy (Haudenosaunee)"),
        ("Which Southwest Native American tribe is famous for weaving intricate wool blankets and creating silver jewelry?", "The Navajo"),
        ("What crop, known as one of the 'Three Sisters' along with beans and squash, was vital to early Native American farming?", "Corn (Maize)"),
        ("What carved wooden poles were created by Pacific Northwest tribes to tell family stories and honor ancestors?", "Totem poles"),
        ("Which Southeastern Native American group lived in chickees (open wooden platforms with thatched roofs) in the Florida Everglades?", "The Seminole"),
        ("What lightweight watercraft did Native Americans craft out of birch bark and wood for river travel?", "Birchbark canoes"),
        ("Fill in the blank: The three main crops grown together by many Native American farmers were corn, beans, and _____.", "squash"),
        ("What term describes people who move from place to place following animal herds for food rather than staying in one village?", "Nomads"),
        ("Which Native American leader helped the English settlers at Plymouth survive their first harsh winter by teaching them how to plant corn?", "Squanto (Tisquantum)"),
        ("What footwear made from soft animal leather was worn by many Native American tribes across North America?", "Moccasins"),
        ("Which Native American tribe originally inhabited the coastal plains and Piedmont regions of Georgia and Alabama before forced removal?", "The Creek (Muscogee)"),
        ("What traditional shell beads were used by Eastern Woodlands tribes as money, gifts, and record-keeping belts?", "Wampum"),
        ("What type of cone-shaped tent covered in buffalo hides was easily packed and moved by Plains tribes?", "A tepee (tipi)")
    ]
    for q, a in g1:
        questions.append((q, a))

    # 2. European Exploration (Q21 - Q40)
    g2 = [
        ("Which Italian explorer, sailing under the flag of Spain in 1492, landed in the Caribbean while searching for a western sea route to Asia?", "Christopher Columbus"),
        ("Which Spanish explorer led an expedition through the American Southeast and Georgia in 1540 looking for gold?", "Hernando de Soto"),
        ("Which Spanish explorer traveled through Florida in 1513 searching for the legendary Fountain of Youth?", "Juan Ponce de León"),
        ("Which French explorer explored the St. Lawrence River in Canada and claimed the land for France in 1534?", "Jacques Cartier"),
        ("Which English explorer, sailing for both England and Holland, searched for the Northwest Passage and has a famous river and bay named after him?", "Henry Hudson"),
        ("What was the name of the ocean trade route exchange of plants, animals, diseases, and ideas between the Old World and the New World?", "The Columbian Exchange"),
        ("What navigation tool used a magnetized needle to help European sailors determine direction?", "A magnetic compass"),
        ("Which Portuguese explorer's crew was the first to sail all the way around the globe (circumnavigate Earth)?", "Ferdinand Magellan"),
        ("What fast, lightweight European sailing ship with triangular sails was developed in the 1400s for ocean travel?", "The Caravel"),
        ("What were Spanish conquerors who explored the Americas in search of gold, land, and glory called?", "Conquistadors"),
        ("What mythical sea route through North America were European explorers searching for to reach Asia faster?", "The Northwest Passage"),
        ("Which explorer claimed the Mississippi River valley for France and named it Louisiana in honor of King Louis XIV?", "René-Robert Cavelier, Sieur de La Salle"),
        ("Fill in the blank: The three main motivations for European explorers were Gold, Glory, and _____.", "God"),
        ("Which Viking explorer reached the coast of North America (Vinland) around the year 1000, centuries before Columbus?", "Leif Erikson"),
        ("What crop brought from the Americas to Europe during the Columbian Exchange became a essential food source across Europe?", "The potato (and corn)"),
        ("Which European nation established early trading posts along the St. Lawrence River and Mississippi River for fur trading?", "France"),
        ("What device used by sailors measured the angle of the sun or stars above the horizon to find latitude at sea?", "An astrolabe"),
        ("Which Spanish explorer was the first European to see the Pacific Ocean from the eastern shore after crossing Panama in 1513?", "Vasco Núñez de Balboa"),
        ("What major negative impact did European exploration have on Native American populations?", "The spread of European diseases like smallpox"),
        ("Which English sea captain was the first Englishman to sail around the world and fought the Spanish Armada in 1588?", "Sir Francis Drake")
    ]
    for q, a in g2:
        questions.append((q, a))

    # 3. Colonial America (Q41 - Q60)
    g3 = [
        ("What was the first permanent English settlement in North America, founded in Virginia in 1607?", "Jamestown"),
        ("What cash crop brought to Jamestown by John Rolfe made the Virginia colony profitable?", "Tobacco"),
        ("What document signed by the Pilgrims in 1620 established self-government and equal laws for the Plymouth Colony?", "The Mayflower Compact"),
        ("Which group of religious settlers founded the Massachusetts Bay Colony in 1630 seeking religious freedom?", "The Puritans"),
        ("Who founded the colony of Pennsylvania in 1681 as a safe haven for Quakers?", "William Penn"),
        ("Which colony was founded by James Oglethorpe in 1732 as a refuge for debtors and a buffer against Spanish Florida?", "Georgia"),
        ("What economic system did Great Britain use where colonies supplied raw materials to the mother country and bought manufactured goods?", "Mercantilism"),
        ("What were the three distinct regions of the original 13 English colonies?", "New England Colonies, Middle Colonies, and Southern Colonies"),
        ("Which colonial region had rocky soil, cold winters, and built an economy on fishing, shipbuilding, and lumber?", "New England Colonies"),
        ("Which colonial region was nicknamed the 'Breadbasket Colonies' because it grew large amounts of wheat, rye, and corn?", "Middle Colonies"),
        ("Which colonial region had rich soil and a warm climate suitable for large plantations growing tobacco, rice, and indigo?", "Southern Colonies"),
        ("What was the first representative assembly of elected lawmakers in colonial Virginia called?", "The House of Burgesses"),
        ("Who was the Powhatan chief's daughter who helped keep peace between Native Americans and early Jamestown settlers?", "Pocahontas"),
        ("What was the forced voyage of enslaved Africans across the Atlantic Ocean to the Americas known as?", "The Middle Passage"),
        ("Fill in the blank: The Plymouth settlers arrived on a ship named the _____ in 1620.", "Mayflower"),
        ("What minister founded Rhode Island after being banished from Massachusetts for advocating religious freedom?", "Roger Williams"),
        ("What term describes a person who agreed to work for a master for 4 to 7 years in exchange for passage to America?", "An indentured servant"),
        ("Which city in Pennsylvania served as an important center of trade, government, and printing during the colonial era?", "Philadelphia"),
        ("What early colonial meetinghouse served as both a place of worship and a town hall for local government decisions?", "The New England meetinghouse"),
        ("How many original British colonies were established along the Atlantic coast of North America?", "13 colonies")
    ]
    for q, a in g3:
        questions.append((q, a))

    # 4. American Revolution (Q61 - Q80)
    g4 = [
        ("What war between Britain and France from 1754 to 1763 left Britain in heavy debt and led to taxing the American colonies?", "The French and Indian War"),
        ("What British law in 1765 taxed paper items like newspapers, legal documents, and playing cards in the colonies?", "The Stamp Act"),
        ("What famous protest slogan expressed colonial anger over paying taxes to Britain without having a vote in Parliament?", "'No taxation without representation!'"),
        ("What 1773 event involved colonists disguised as Native Americans dumping 342 chests of British tea into Boston Harbor?", "The Boston Tea Party"),
        ("Who made a famous midnight ride in April 1775 to warn colonial minutemen that British troops were marching toward Lexington?", "Paul Revere"),
        ("Where were the first battles of the American Revolutionary War fought in April 1775?", "Lexington and Concord"),
        ("Who wrote the primary draft of the Declaration of Independence in 1776?", "Thomas Jefferson"),
        ("On what exact date was the Declaration of Independence formally adopted by the Continental Congress?", "July 4, 1776"),
        ("Who was appointed commander-in-chief of the Continental Army during the American Revolution?", "George Washington"),
        ("What pamphlet written by Thomas Paine in 1776 persuaded thousands of colonists to support independence from Britain?", "Common Sense"),
        ("Which Revolutionary War battle in New York in 1777 was the major turning point because it convinced France to join the American side?", "The Battle of Saratoga"),
        ("Where did George Washington and his Continental Army endure a harsh, freezing winter of training from 1777 to 1778?", "Valley Forge, Pennsylvania"),
        ("In which 1781 Virginia battle did British General Cornwallis surrender, effectively ending the Revolutionary War?", "The Battle of Yorktown"),
        ("What treaty officially ended the American Revolution in 1783 and recognized the independence of the United States?", "The Treaty of Paris (1783)"),
        ("What secret patriotic group organized by Samuel Adams protested British taxes through rallies and boycotts?", "The Sons of Liberty"),
        ("Who was the first person killed at the Boston Massacre in 1770, widely considered a hero of the American Revolution?", "Crispus Attucks"),
        ("Who famously declared, 'Give me liberty, or give me death!' during a speech in Virginia in 1775?", "Patrick Henry"),
        ("Which French nobleman joined the Continental Army and became a trusted general and friend to George Washington?", "Marquis de Lafayette"),
        ("What term was used to describe American colonists who stayed loyal to King George III during the War?", "Loyalists (or Tories)"),
        ("What term was used to describe American colonists who fought for independence from Great Britain?", "Patriots")
    ]
    for q, a in g4:
        questions.append((q, a))

    # 5. U.S. Constitution and Government Basics (Q81 - Q100)
    g5 = [
        ("What was the first written plan of government for the United States, which proved too weak to govern effectively?", "The Articles of Confederation"),
        ("In what city and year was the Constitutional Convention held to create the U.S. Constitution?", "Philadelphia in 1787"),
        ("Who is known as the 'Father of the Constitution' for his key role in drafting and promoting the U.S. Constitution?", "James Madison"),
        ("What is the opening introduction sentence of the U.S. Constitution that begins with 'We the People' called?", "The Preamble"),
        ("How many main branches of government are created by the U.S. Constitution?", "Three branches"),
        ("Which branch of government makes laws and consists of the Senate and House of Representatives (Congress)?", "The Legislative Branch"),
        ("Which branch of government is led by the President and enforces the nation's laws?", "The Executive Branch"),
        ("Which branch of government includes the Supreme Court and interprets laws to ensure they agree with the Constitution?", "The Judicial Branch"),
        ("What system prevents any one branch of government from gaining too much power over the others?", "Checks and balances"),
        ("What are the first ten amendments to the U.S. Constitution, which protect individual freedoms, called?", "The Bill of Rights"),
        ("Which First Amendment freedom protects the right of citizens to practice any religion or no religion at all?", "Freedom of religion"),
        ("How many justices serve on the United States Supreme Court?", "9 justices"),
        ("How many Senators does each state elect to represent them in the U.S. Senate?", "2 Senators"),
        ("How is the number of Representatives in the House of Representatives chosen for each state?", "Based on the state's population"),
        ("What is a formal change or addition made to the U.S. Constitution called?", "An amendment"),
        ("What power allows the President to reject a bill passed by Congress?", "A veto"),
        ("Fill in the blank: The highest court in the United States is the _____ Court.", "Supreme"),
        ("What constitutional principle divides power between the national government and state governments?", "Federalism"),
        ("How long is one term of office for the President of the United States?", "4 years"),
        ("What document acts as the supreme law of the land in the United States?", "The U.S. Constitution")
    ]
    for q, a in g5:
        questions.append((q, a))

    # 6. Westward Expansion (Q101 - Q120)
    g6 = [
        ("What 1803 land deal doubled the geographic size of the United States under President Thomas Jefferson?", "The Louisiana Purchase"),
        ("Which country sold the Louisiana Territory to the United States for $15 million in 1803?", "France (ruled by Napoleon Bonaparte)"),
        ("Which two explorers were sent by President Jefferson to explore the newly acquired Louisiana Territory to the Pacific?", "Meriwether Lewis and William Clark"),
        ("Which Shoshone woman acted as an invaluable guide and interpreter for the Lewis and Clark expedition?", "Sacagawea"),
        ("What 2,000-mile pioneer trail stretched from Missouri to the Pacific Northwest, traveled by thousands in covered wagons?", "The Oregon Trail"),
        ("What 19th-century belief held that the United States was destined to expand across the continent from ocean to ocean?", "Manifest Destiny"),
        ("What major event in 1849 caused over 80,000 gold seekers ('forty-niners') to rush to California?", "The California Gold Rush"),
        ("What 1836 battle in San Antonio, Texas involved a small group of Texan defenders holding off a Mexican army for 13 days?", "The Battle of the Alamo"),
        ("What invention by Samuel Morse in 1844 allowed messages to be sent rapidly across long distances using electric wires?", "The telegraph"),
        ("What engineering marvel completed in 1869 connected the East Coast and West Coast of the U.S. by rail?", "The Transcontinental Railroad"),
        ("What 1838 forced removal of the Cherokee nation from their homeland in Georgia to Oklahoma resulted in thousands of deaths?", "The Trail of Tears"),
        ("What law passed in 1862 offered 160 acres of free Western land to settlers who promised to farm it for 5 years?", "The Homestead Act"),
        ("What covered wagon with large wooden wheels was commonly used by pioneer families traveling west?", "A Conestoga wagon"),
        ("Fill in the blank: The gold seekers who rushed to California in 1849 were nicknamed the '_____'.", "Forty-Niners"),
        ("Which President signed the Indian Removal Act into law in 1830?", "Andrew Jackson"),
        ("What war fought from 1846 to 1848 resulted in the U.S. gaining land that became California, Nevada, Utah, and Arizona?", "The Mexican-American War"),
        ("What steam-powered transportation innovation in the 1800s made river travel faster and easier against water currents?", "The steamboat"),
        ("Which mountain range presented a steep and dangerous obstacle for pioneers traveling to California and Oregon?", "The Rocky Mountains"),
        ("What territory did the United States acquire from Spain in 1819 through the Adams-Onís Treaty?", "Florida"),
        ("What fast horse-and-rider mail delivery system operated between Missouri and California in 1860-1861?", "The Pony Express")
    ]
    for q, a in g6:
        questions.append((q, a))

    # 7. Civil War & Reconstruction (Kid-Friendly) (Q121 - Q140)
    g7 = [
        ("What main economic and moral issue divided the Northern states and Southern states prior to the Civil War?", "Slavery"),
        ("Who was elected President of the United States in 1860, leading 11 Southern states to secede from the Union?", "Abraham Lincoln"),
        ("What name was taken by the 11 Southern states that broke away to form their own government during the Civil War?", "The Confederate States of America (The Confederacy)"),
        ("Where were the first shots of the American Civil War fired on April 12, 1861?", "Fort Sumter, South Carolina"),
        ("What secret network of routes and safe houses helped enslaved people escape to freedom in the North and Canada?", "The Underground Railroad"),
        ("Who was the famous 'conductor' on the Underground Railroad who escaped slavery and led over 300 people to freedom?", "Harriet Tubman"),
        ("What 1863 presidential order issued by Abraham Lincoln declared freedom for enslaved people in rebelling Southern states?", "The Emancipation Proclamation"),
        ("Which 1863 battle in Pennsylvania was the deadliest battle of the Civil War and a major turning point for the Union?", "The Battle of Gettysburg"),
        ("What famous 2-minute speech delivered by President Lincoln in 1863 honored fallen soldiers and dedicated a cemetery?", "The Gettysburg Address"),
        ("Who was the lead general of the Union Army who accepted the Confederate surrender at Appomattox Court House?", "General Ulysses S. Grant"),
        ("Who was the lead general of the Confederate Army of Northern Virginia during the Civil War?", "General Robert E. Lee"),
        ("Where did General Lee surrender to General Grant on April 9, 1865, effectively ending the Civil War?", "Appomattox Court House, Virginia"),
        ("Which Constitutional Amendment permanently abolished slavery throughout the entire United States in 1865?", "The 13th Amendment"),
        ("Which Constitutional Amendment granted citizenship and equal protection of the laws to all persons born in the U.S.?", "The 14th Amendment"),
        ("Which Constitutional Amendment declared that citizens cannot be denied the right to vote based on race or former enslavement?", "The 15th Amendment"),
        ("What period of rebuilding and reuniting the nation following the Civil War lasted from 1865 to 1877?", "Reconstruction"),
        ("What federal agency was established in 1865 to help formerly enslaved people and poor Southerners with food, medical care, and schools?", "The Freedmen's Bureau"),
        ("Historical fact check: Extremist hate groups like the Ku Klux Klan formed after the Civil War to prevent formerly enslaved people from exercising their rights. Were their actions harmful and historically wrong?", "Yes, their actions were harmful, unlawful, and historically wrong."),
        ("What Northern military campaign led by General William T. Sherman marched across Georgia in 1864, capturing Atlanta and Savannah?", "Sherman's March to the Sea"),
        ("Who was an escaped enslaved man who became a famous abolitionist orator, author, and advisor to President Lincoln?", "Frederick Douglass")
    ]
    for q, a in g7:
        questions.append((q, a))

    # 8. Important Historical Figures (Q141 - Q160)
    g8 = [
        ("Which founding father was an author, printer, scientist, inventor of bifocals, and ambassador to France?", "Benjamin Franklin"),
        ("Who was the first President of the United States and is known as the 'Father of Our Country'?", "George Washington"),
        ("Which brave woman risked her life during the Civil War to nurse wounded soldiers and later founded the American Red Cross?", "Clara Barton"),
        ("Which women's rights leader campaigned for decades for women's right to vote (suffrage) in America?", "Susan B. Anthony"),
        ("Which inventor perfected the incandescent light bulb and created the phonograph at his Menlo Park laboratory?", "Thomas Edison"),
        ("Which inventor made the first successful telephone call in 1876, saying 'Mr. Watson, come here'?", "Alexander Graham Bell"),
        ("Which two brothers built and flew the world's first successful motor-operated airplane at Kitty Hawk, North Carolina in 1903?", "Orville and Wilbur Wright (The Wright Brothers)"),
        ("Which seamstress in Montgomery, Alabama refused to give up her bus seat in 1955, sparking the Montgomery Bus Boycott?", "Rosa Parks"),
        ("Which civil rights leader delivered the famous 'I Have a Dream' speech during the 1963 March on Washington?", "Dr. Martin Luther King Jr."),
        ("Which African American scientist and inventor developed over 300 uses for peanuts and crop rotation methods at Tuskegee Institute?", "George Washington Carver"),
        ("Who was the female aviator who became the first woman to fly solo across the Atlantic Ocean in 1932?", "Amelia Earhart"),
        ("Which native Georgian became the 39th President of the U.S. and won the Nobel Peace Prize for his humanitarian work?", "Jimmy Carter"),
        ("Which industrialist revolutionized automobile manufacturing by introducing the assembly line for the Model T car?", "Henry Ford"),
        ("Which pioneer woman recorded her experiences growing up on the Midwest prairie in the 'Little House on the Prairie' books?", "Laura Ingalls Wilder"),
        ("Who was the first African American player in Modern Major League Baseball, breaking the color barrier with number 42?", "Jackie Robinson"),
        ("Which Supreme Court Justice was the first African American appointed to the U.S. Supreme Court, winning Brown v. Board before?", "Thurgood Marshall"),
        ("Which female Native American guide accompanied Lewis and Clark across the western territory?", "Sacagawea"),
        ("Which President signed the Emancipation Proclamation and led the country through the Civil War?", "Abraham Lincoln"),
        ("Which early colonial leader of Georgia was a British general who befriended Chief Tomochichi?", "James Oglethorpe"),
        ("Which female doctor and nurse during the Civil War was the only woman ever awarded the Congressional Medal of Honor?", "Dr. Mary Edwards Walker")
    ]
    for q, a in g8:
        questions.append((q, a))

    # 9. Geography & Map Skills (Q161 - Q175)
    g9 = [
        ("What imaginary line drawn horizontally around the middle of the Earth divides it into Northern and Southern Hemispheres?", "The Equator"),
        ("What imaginary line drawn vertically at 0 degrees longitude divides the Earth into Eastern and Western Hemispheres?", "The Prime Meridian"),
        ("What diagram on a map shows cardinal directions (North, South, East, West) and intermediate directions?", "A compass rose"),
        ("What map feature explains the meaning of symbols, colors, and lines used on the map?", "A map key (or legend)"),
        ("What map tool allows you to measure real-world distances between locations on a map?", "A map scale"),
        ("What type of map shows boundaries between countries, states, and cities?", "A political map"),
        ("What type of map shows natural landforms like mountains, rivers, plains, and elevation?", "A physical map"),
        ("How many continents are on planet Earth?", "7 continents"),
        ("How many major oceans are recognized on planet Earth?", "5 oceans"),
        ("What is the longest river in the United States?", "The Missouri River (flows into the Mississippi)"),
        ("Which major mountain range runs along the eastern region of the United States from Canada to Georgia?", "The Appalachian Mountains"),
        ("Which massive mountain range stretches along the western part of North America from Canada down through New Mexico?", "The Rocky Mountains"),
        ("What line of latitude is located at 0 degrees latitude?", "The Equator"),
        ("Lines of latitude run east and west, measuring distances North and South of which line?", "The Equator"),
        ("Lines of longitude run north and south, measuring distances East and West of which line?", "The Prime Meridian")
    ]
    for q, a in g9:
        questions.append((q, a))

    # 10. Basic Economics (Goods, Services, Trade) (Q176 - Q190)
    g10 = [
        ("What term describes physical objects that are manufactured, bought, and sold, such as clothing, food, and toys?", "Goods"),
        ("What term describes work performed by a person for someone else, such as a haircut, doctor visit, or car repair?", "Services"),
        ("What economic term describes a person who buys and uses goods and services?", "A consumer"),
        ("What economic term describes a business or person who makes or supplies goods and services?", "A producer"),
        ("What economic principle states that when supply is low and demand is high, prices tend to go up?", "The Law of Supply and Demand"),
        ("What condition occurs when there is not enough of a resource or product to satisfy everyone's wants?", "Scarcity"),
        ("What term describes the value of the next best choice you give up when making an economic decision?", "Opportunity cost"),
        ("What term refers to goods brought into a country from another nation for sale?", "Imports"),
        ("What term refers to goods shipped out of a country to be sold in another nation?", "Exports"),
        ("What tax is added to the price of items purchased in stores to fund state and local governments?", "Sales tax"),
        ("What system allows people to trade goods or services directly without using paper money or coins?", "Bartering"),
        ("What is money earned regularly through work or investments called?", "Income"),
        ("What is a detailed plan for how to spend and save income over a period of time called?", "A budget"),
        ("Fill in the blank: If you choose to buy a $10 book instead of a $10 video game, the video game is your _____ cost.", "opportunity"),
        ("What type of economy relies on business competition and private ownership without heavy government control?", "A market economy (or free enterprise)")
    ]
    for q, a in g10:
        questions.append((q, a))

    # 11. Civics (Rights, Responsibilities, Citizenship) (Q191 - Q200)
    g11 = [
        ("What is a fundamental civic duty of adult U.S. citizens during government elections?", "Voting"),
        ("What promise of loyalty to the United States and its flag is recited in American schools?", "The Pledge of Allegiance"),
        ("What is the official national anthem of the United States, written by Francis Scott Key in 1814?", "'The Star-Spangled Banner'"),
        ("What gift from France standing in New York Harbor symbolizes freedom and welcomes immigrants to America?", "The Statue of Liberty"),
        ("What famous ringing bell located in Philadelphia, Pennsylvania features a large crack and symbolizes independence?", "The Liberty Bell"),
        ("What majestic bird is the official national bird and symbol of the United States?", "The Bald Eagle"),
        ("What is the process by which a person born in another country becomes a naturalized U.S. citizen?", "Naturalization"),
        ("Which civic responsibility requires citizens to serve on a panel in court when summoned to help decide a legal trial?", "Jury duty"),
        ("Fill in the blank: Under the rule of law, _____ must follow the law, including government leaders.", "everyone"),
        ("What official U.S. document guarantees basic rights like freedom of speech, freedom of the press, and peaceful assembly?", "The U.S. Constitution (Bill of Rights)")
    ]
    for q, a in g11:
        questions.append((q, a))

    return questions

def main():
    questions = generate_200_g5_history()
    print(f"Generated {len(questions)} Grade 5 History questions.")

    with open(OUT_TXT_FILE, "w", encoding="utf-8") as f:
        for idx, (q, a) in enumerate(questions, start=1):
            f.write(f"Q{idx}: {q}\n")
            f.write(f"A{idx}: {a}\n\n")

    print(f"✅ Saved Q1-Q200 text output to {OUT_TXT_FILE}")

if __name__ == "__main__":
    main()

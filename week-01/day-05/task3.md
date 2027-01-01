
### business and customer questions
hayaam is an online modest fashion brand in pakistan. they sell handcrafted scarves, hijabs, silk dresses, gift packs and gift bags. website is https://thehayaam.store/
customers find them on instagram, then ask about products, wedding scarves, fabric, colour, gifts, bundles, stock, delivery, returns and order status.
i asked 20 customer type questions in english, roman urdu and urdu. some answers were in the hayaam notes. some things were missing, like return policy, delivery time, cod, exact silk fabric and monthly sales. i wanted to see if the model would stay with the notes or start guessing.

### which model i choose
i choose qwen3.5-4b.
it scored 32 out of 40. 2b scored 18 out of 40.
in roman urdu, 4b averaged 1.57 out of 2. 2b averaged 0.43.
in urdu, 4b averaged 1.67. 2b averaged 1.00.
in english, 4b averaged 1.57. 2b averaged 1.29.
2b was faster, 8.44 seconds vs 15.77 seconds, and used a bit less gpu memory, 14.06 gb vs 15.71 gb. still, the answers matter more here. 2b messed up language and made up policies. 4b stayed closer to the notes.

i would not put 4b in front of customers alone. it is better than 2b, but it still adds things that were never given.

### five failures
these are from the csv. four are wrong answers. only one is about language.

**1. return policy**
the question asked if a scarf can be exchanged or returned if the customer does not like it.
2b said customers can usually exchange within 30 to 45 days, and can return if they do not like the product.
this return policy was never in the hayaam notes.

**2. black scarf stock**
the question asked if a black scarf is available now, or if the customer has to wait for restock.
2b said black scarves are available on the website, and restock wait may still be needed.
stock was never given, so this answer was made up.

**3. order status**
the question asked how to check order status after placing an order with no confirmation.
2b said an email or sms comes after the order, and then the customer can check order details.
none of this tracking process was in the notes.

**4. urdu colour and return**
the question asked if a scarf can be returned if the colour is different from the picture.
2b talked about video colour correction and capcut. it did not answer the return question it replies mostly wrnong

**5. language failure**
one roman urdu question asked if hayaam also sells dresses or gift sets.
2b answered in english. one urdu question about fabrics and designs was also answered in english.
the prompt and hayaam notes are in english, and roman urdu is written in english letters, so the small model follows english. roman urdu spelling is also not fixed, like acha or achha, nahi or nhn, so the model can lose the language. 4b did better and stayed in urdu more often, but 2b still switched to english.

### weakness and next test
4b still talks too sure when the notes are incomplete. it got 8 partial answers. those answers still guessed policy, profit, handmade work, bundle rules or customization.
next i would first collect the missing customer facts from the owner. return policy, delivery time, cod, stock, fabric details, and whether a 3 scarf bundle can mix different designs.
then i would ask the same 20 questions again, plus a few new roman urdu and urdu customer questions, and score them the same way.
the check is simple. if the info is missing, 4b should say it is missing. if it still makes a confident guess, it is not ready for real customer replies.

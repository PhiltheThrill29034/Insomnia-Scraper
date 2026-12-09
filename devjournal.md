## Project Journal

I want to document my progress while making this project. I will be writing down what I learn each study block, to keep myself motivated. 

**22/11/2026**
What I learned: 
- Getting a request on a webpage, like, fetching it, is just a big html soup. 
- BeautifulSoup library helps us scan that soup and get what interests us. 
- Learned how to inspect webpage elements! Right click -> inspect -> click that little square with the cursor on the top left and then click the element you want

Next time, I want to: 
- Get the price, description of the listing object, print it out
- Brainstorm a bit on how I want this to evolve

**23/11/2026**
What I learned: 
- Insomnia listings are \<article> elements, inside lives the title, price. That is where I hit
- Elements have a bunch of tags seperated by spaces. That is for CSS to decide how to customize em

**24/11/2026**
What I learned:
- `select` in `BeautifulSoup` is a CSS selector. We can pass in the arguments like we would write them in html code like `select_one("h4 a")`, allowing us to get parent \<h4> elements and child \<a> elements in one line
- with `find` in `BeautifulSoup` you have to select one tag at a time. The `select_one("h4 a")` equivalent would be `find("h4").find("a")`
- Generally learnt some cool `BeautifulSoup` methods


**29/11/2026**
Generally, it was a bad session. I got stuck. Bad, this is what I learned:
What I learned:
- Every button is just an \<a> tag. To "click" it inside our program, we just pass the link to `requests`

Next time I want to:

    - Properly filter out the bad listings
    - Add a database, find out WHY i need a database even
    - Show up !

**30/11/2026**
good session. learned lot of stuff, though i let ai handle most. i will leave myself some space to think next time

What I learned:
- `any` in python matches if any of the conditions are true. Example: `any(word in clean_text for word in list)`
- added an immutable list of banned words and safe words. used em to implement the filtering logic. first removed from the text the safe phrases (like "οχι ανταλλαγες") and then caught remaining culprits
- you can do a range check like this `5 <= price_int <= 350` in python. Cool

Next time, I want to:
- wire up the gemini api
- polish it
- as always: show up. staring at the screen and doing nothing counts. 

**1/12/2026**

Happy new Month! today I was mentally shitty. still showed up. this is what happened:

What I learned:
- used what I learned in the previous sessions! buttons are just links hiding in an html soup. I found it in inspect, looped through pages, starting from the main front page
- json library in python is pretty cool. lets us load the file as a dictionary using `json.loads` and also save, with a dictionary as an argument that is parsed to a json after using `json.loads`
- dont try to make it flashy. make it work first

Next time, I want to:
- wire up the api this time
- think of how i can evolve this, make it better
- show up. believe in myself

**2/12/2026**

Hi! I gotta go, so I am gonna make it quick. It was a kinda meh session. Got tangled up in gemini api keys and telegram bots. Next time, I try to understand this better. I showed up today even though I didn't want to. That is a win for me. 

What I learned:
- a .env file is a cool special file used to store info that is not supposed to go public. For example, gemini api keys, db connections. 
- dotenv library in python manages that .env file. Using the method load_dotenv we can pull all the keys we have written in there!!!

Next time, I want to:
- sit with my project and understand it a bit better
- work through any problems and not talk down to myself
- figure out how to wire up the gemini api key, see it run. 

You are great. Do not be discouraged. 

**3/12/2026**
wow. it works. i don't know if I feel that good, AI did most of the work. I tried. I understand most of it. I will try to make it better, polish it. 

What I learned:
- shit is too complex. a million libraries, methods, so much stuff. You cannot learn all of it. No way. No. Way. 
- you can create large strings in python with new lines using parentheses and the f - string. Example: 

```
(
    f"{variable}HEllo!!"

    f"Something else babababab
    
)
```

Next time, I want to:
- I don't really know. I feel defeated by the AI man. 
- Showing up is enough4

**6/12/2026**

Hello!! I showed up today, even after a full day trip. Tired. Stopping. Don't want to be debugging shit in the morning. 

What I learned:
- Wired up a database for cleaner storage. `sqlite3` is a library you can import in python that provides a DB API
- got reminded of basic DB operations. `INSERT into x VALUES()`, `CREATE TABLE`. Good stuff

Next time, I want to:
- Get this thing running to really see how it works.
- Find out how i can have it running 24/7

**8/12/2026**

Hello. I sat too long today. I have to rest. 25 minute timer turned into 2 hour cram. NOT good.

What I learned:
- wired up the DB better and set it to be saved in a specific directory
- the lite LLM is a bit weak. I gotta see to that

Next time, I want to:
- Stop at 25 mins and take a break.
- Test run again. 
- Show up



  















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












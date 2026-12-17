# phishclassifier
Can you tell a link is phishing just by looking at it? I wanted to find out, so this project trains a random forest on simple things in a URL: how long it is, how many dots, hyphens and digits it has, and a few other clues.

I used the PhiUSIIL Phishing URL Dataset by Prasad and Chandra (2024), shared under CC BY 4.0. It has 134,850 legitimate URLs and 100,945 phishing ones.

What the model sees	
        Accuracy	Phishing precision	Phishing recall
Full URL	99%         	1.00	            0.97
Hostname only	80%	      0.89	            0.54

99% looks great, but it's too good to be true. Every legitimate URL in this dataset starts with https://www. and has nothing after the domain. Phishing URLs are much more varied, so the model can cheat by learning what the legitimate ones look like.

When I cut each URL down to its hostname and removed www., accuracy fell to 80% and the model missed almost half of the phishing hosts in the test set. That's a more honest picture, though the data may have other biases too.

What I'd try next
Add legitimate URLs that have real paths.
Test on newer links from a different source.
Try more features and compare against a simple baseline.

Careful: some of these URLs may be dangerous, so don't open them.

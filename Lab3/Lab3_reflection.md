Can you access _name directly using channel._name outside the class?

Answer: NO, you cannot, as you can see in the code, if you try to, you will get an error message.

Add code in main() to check this behavior.

Can you access __video_count directly using channel.__video_count?

Answer:NO you also cannot, I wrote the code into the comments as well in my code, but as you can see it does not work.

What exception (if any) is raised?
You get """AttributeError: 'YouTubeChannel' object has no attribute 'name' """

How can you access it using name mangling? Show the syntax and test it in main().

You can run this, print(channel_YouTubeChannel__video_count)
In order to access through name mangling
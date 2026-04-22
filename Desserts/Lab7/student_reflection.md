## Answers to Reflection Questions

1. We use default_factory in order to make sure that with each new student, they all have there
    own seperate lists, and don't share the same one.
2. All student objects would point to the same list in memory, which would make it so the data would get jumbled up.

3. Now all of the logic can live in the student object itself, which will un-complicated our main program.
i ran `day-05.ipynb` on kaggle with a tesla t4 gpu. i turned on gpu and internet, added the hayaam business context, and used the kaggle secret `modeleval-task` for huggingface login.
then i ran all cells. it loads qwen3.5-2b and qwen3.5-4b, asks the same 20 hayaam customer questions, and saves the answers.
after that i scored all 40 answers myself in the last cell, with 0, 1 or 2.
my final result: 4b scored 32 out of 40. 2b scored 18 out of 40.
4b took 15.77 seconds on average and 2b took 8.44 seconds. 4b also used 15.71 gb gpu memory and 2b used 14.06 gb. the answers still matter more here.


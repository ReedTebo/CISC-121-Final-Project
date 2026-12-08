# CISC-121-Final-Project
Final project for my Queen's CISC 121 course

[README-2.md](https://github.com/user-attachments/files/36055314/README-2.md)
# **Path Finder Simulator**

# **Project Video:** 

Here is a link to my video explanation (on YouTube) [https\://www\.youtube.com/watch?v=Ljn4kxbMacU](https://www.youtube.com/watch?v=Ljn4kxbMacU)) 

# **Project Description:** 

   
This project involves using BFS, DFS and Dijkstra’s algorithm to find the best pathway between a start point and an end point on a grid. The user places walls on the grid, which the chosen path is not allowed to pass through, and the simulator then applies the selected algorithm to the grid to find a pathway. Its purpose is to demonstrate (through the simulation animation) the difference in these algorithms, and in practice it effectively does this especially with the difference between bfs and dfs. You can clearly see the difference in the queue-based and stack-based approach as the bfs searches many different paths at one time and the dfs will search one path until it can’t anymore, then revert back to the most recent step where there is a possible next move. 

# **Features:**

* Breadth First Search  
* Depth First Search  
* Dijkstra’s Searching Algorithm  
* Interactive grid  
  * Add walls  
  * Adjust start point  
  * Adjust end point  
* Run search  
* Pause search  
* Run single step in search  
* Reset the search  
* Randomize wall placement  
* Clear grid  
* Adjust the animation speed  
* Statistics  
  * Visited nodes  
  * Final path length (in grid blocks)  
  * Search time

# **Technologies Used:**

* Python3  
* Pygame  
* heapq

# **Installation and Running the Application:**

(Need git and python3 installed)

**Step 1: Clone git repository (run in terminal)**  
git clone https\://github.com/ReedTebo/CISC-121-Final-Project

**Step 2: Enter cloned directory (run in terminal)**  
cd CISC-121-Final-Project

**Step 3: Install dependencies (run in terminal)**  
python3 \-m pip install \-r requirements.txt

**Step 4: Run the project (run in terminal)**  
python3 PathFinderSimulator.py

# **Lessons Learned:** 

| Test Case | Expected Result | Initial Result | Final Status |
| :---- | :---- | :---- | :---- |
| Launch the application with an organized layout | The Pygame GUI opens successfully showing grid and adjustment settings  | Initially failed due to an incorrect “\_\_name\_\_” condition Also some GUI elements (buttons, grid) were incorrectly placed and needed fixing | Fixed |
| Run BFS on empty grid | Find a path from start to end while correctly implementing the BFS algorithm | Successfully found path | Pass |
| Run BFS on grid with walls  | Find path from start to end avoiding the walls | Successfully found a path | Pass |
| Run DFS on grid with walls | Find path from start to end avoiding the walls | Successfully found a path | Pass |
| Run Dijkstra’s algorithm on grid with walls | Find path from start to end avoiding the walls | Successfully found path | Pass |
| Ensure statistics are working | When running each search, the timer, visited nodes and path length are all accurate | Failed → Timer wasn’t working correctly   | Fixed |
| Reset Simulation | All blocks on the grid are reset, and the statistics are reset as well | Failed → statistics did not reset  | Fixed |

**What new programming concepts or skills did you learn?**

* BFS, DFS, Dijkstra’s algorithm (searching algorithms)   
  * Specifically how BFS and Dijkstra’s algorithm find the best path, while DFS does not necessarily   
* Pygame   
* Stacks and queues and how to apply them

**What challenges did you encounter?**

* My main challenge was with the GUI and making sure that all of the elements were in the correct place. I also had some trouble with opening the GUI because my name didn’t include proper underscores before and after it

**What testing approaches did you apply?** 

* I used manual testing to test the functionality of the program. This involved running the application and checking each button and algorithm to ensure that they worked correctly   
* I also used terminal output to identify errors that came up when the code was executed. 

**Which test cases failed, and why?** 

* Running the application → Trouble opening the application because my \_\_name\_\_ was set to “main” and not “\_\_main”  
* Ensure stats are working → The timer wasn’t working as I simply forgot to import time to the code. After doing this it worked correctly  
* Reset Simulation → The statistics section did not reset (I forgot to reset those elements in my reset\_search function). Fixed by simply resetting those variables to their defaults. 

**How did you identify and resolve bugs?**

* I identified bugs through manual testing and looking in the terminal  
* To resolve them, I used the debug tool in pycharm which let me pause code and inspect specific variables to see if they are working correctly. I also would research online for specific functions (mainly in pygame) if a bug was found with the GUI. 

**What would you do if you started the project again?** 

* I would have set some time at the start to solely focus on understanding pygame, as I believe this would have been a more efficient process than the trial-and-error process that I ended up using.   
* I also would test individual components rather than testing them in groups. For example much of my GUI code was tested together, which gave me a large number of bugs to solve at once which was confusing and inefficient.   
* Spend more time learning the algorithms simply because I find them interesting and may have been able to come up with more statistics to display. 

# **Opportunities:**

In the future, I would like to extend this application by:

* Furthering the depth of the statistics section: Allowing the user to understand more about how the algorithm was deployed  
* BFS and Dijkstra’s find the best path but DFS does not necessarily. So, let DFS run until it finds the best path   
* Direct comparisons: Let them run side-by-side (on identical grids) to provide a better understanding of the algorithm’s differences  
* Adding audio to the user interface to make it more engaging 

# **Wins:** 

**What are you most proud of achieving?** 

* I am most proud of successfully learning and understanding the three searching algorithms: BFS, DFS and Dijkstra’s algorithm. This has tremendously helped my algorithmic understanding and thinking, as well as my comprehension of stacks and queues and how they can be applied. 

**What did you particularly enjoy?** 

* I enjoyed the process of making the GUI interactive and aesthetically pleasing. This came with learning a lot about how pygame works. 

What surprised you during development? 

* Before starting this project I knew general ideas of how BFS and DFS worked, however I had no knowledge of Dijkstra's algorithm. What surprised me was how similar Dijkstra’s algorithm was to BFS. 

Did you accomplish something you thought would be difficult? 

* Yes, I thought that implementing the GUI would be difficult to do within the timeframe of this project, however through online sources and perseverance I was able to complete it. 

How has this project helped you grow as a programmer? 

* It has deepened my knowledge of searching algorithms  
* Furthered my knowledge of stacks/queues and how they can be applied  
* Furthered my understanding of how searching algorithms can differ in speed and paths  
* Learned how to use pygame

# **Acknowledgements:** 

1) GeeksforGeeks. (2026, October 25). *Find shortest paths from source to all vertices using Dijkstra’s algorithm*. [https\://www\.geeksforgeeks.org/dsa/dijkstras-shortest-path-algorithm-greedy-algo-7/](https://www.geeksforgeeks.org/dsa/dijkstras-shortest-path-algorithm-greedy-algo-7/)   
2) GeeksforGeeks. (2026a, October 17). *Breadth first search or BFS for a graph*. [https\://www\.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/](https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/)   
3) GeeksforGeeks. (2026b, October 17). *Depth first search or DFS for a graph*. [https\://www\.geeksforgeeks.org/dsa/depth-first-search-or-dfs-for-a-graph/](https://www.geeksforgeeks.org/dsa/depth-first-search-or-dfs-for-a-graph/)   
4) Pygame.draw \- pygame v2.6.0 documentation. (n.d.). [https\://www\.pygame.org/docs/ref/draw.html](https://www.pygame.org/docs/ref/draw.html)   
5) *Python yield keyword*. W3Schools. (n.d.). [https\://www\.w3schools.com/python/ref\_keyword\_yield.asp](https://www.w3schools.com/python/ref_keyword_yield.asp)   
6) YouTube. (n.d.). YouTube. [https\://www\.youtube.com/watch?v=EFg3u\_E6eHU](https://www.youtube.com/watch?v=EFg3u_E6eHU) 

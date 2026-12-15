##### A H A N D S - O N B O O K F O R Y A S H W A R D H A N V E R M A
Beyond
Core Java
Everything between "I know core Java" and "I can build
and explain a real backend". Taught slowly, with pictures,
stories and code you can keep.
Maven · Git · JUnit · Docker Modern Java · Concurrency
SQL · Indexes · Transactions · Locks HTTP · REST
Spring Boot · JPA · Security · Batch
H OW T H I S B O O K T E AC H E S
One idea at a time, starting from a picture or a story you already know
A commented revision card of code after every concept, so revising takes minutes
Pause and predict boxes, because guessing first is how things stick
Practice and interview questions with answers at the end of each chapter
First edition · November 2026 Keep a laptop open. This is a doing book.
2Beyond Core Java
What is inside
S TA R T H E R E
Read this first 3
PA R T 1 · T O O L S O F T H E T R A D E
1. Maven 6
2. Git 13
3. Testing with JUnit 5 20
4. Docker 28
PA R T 2 · J AVA B E YO N D T H E B A S I C S
5. Modern Java 17 to 21 34
6. Concurrency 43
PA R T 3 · DATA B A S E S , P R O P E R LY
7. SQL that actually gets used 57
8. Indexes and EXPLAIN 68
9. Transactions and isolation 77
10. Locking, queues and idempotency 86
11. JDBC 98
12. Flyway and database migrations 104
PA R T 4 · H O W T H E W E B TA L K S
13. HTTP and REST 109
14. Servlets in fifteen minutes 121
PA R T 5 · S P R I N G
15. Spring core: beans and dependency injection 125
16. Building REST APIs with Spring Boot 135
17. Hibernate and JPA 144
18. Spring Data JPA and JdbcTemplate 154
19. Spring transactions, properly 162
20. Spring Security 174
21. Testing Spring applications 185
22. Spring Batch 194
PA R T 6 · G O O D T O K N O W
23. Good to know: logging, caching, Kafka, microservices, CI 204
PA R T 7 · B R I N G I T T O G E T H E R
24. Build it yourself: the capstone 211
25. The interview room 216
3Beyond Core Java
W E L C O M E zqzq00_startqzqz
Read this first
Ten minutes here will save you ten hours later. This is how the book works and
how to get the most out of it.
Start here ⏱ 10 minutes
I N T H I S C H A P T E R
Hello
You already know core Java. You can write classes, loops, collections and exceptions. That is a real
skill, and it is also about 30% of what a backend job asks for.
The other 70% is everything around the language: how projects are built, how data is stored safely, how
programs talk over the internet, and how Spring ties it together. Most courses rush through that part
with a 30-minute video per topic. This book does the opposite. It goes slowly through the things that
actually trip people up.
🎬 P I C T U R E T H I S Why backend work feels hard at first
Imagine you learned to drive in an empty parking lot. You know the clutch, the gears, the steering.
Then someone puts you on a busy road in Indore at 6 pm.
Nothing about the car changed. What changed is that other people are on the road at the same
time, and now you need rules: lanes, signals, who goes first.
Backend code is the busy road. Your Java is fine. What is new is that a hundred users hit your code
at the same moment, the database is shared, the network fails halfway, and money is involved.
Most of this book is about the rules of that road.
How each chapter is built
Every chapter follows the same rhythm, so you always know where you are.
Story
why this exists ➜
Idea
one concept, small ➜
Revision card
commented code ➜
Predict
guess the output ➜
Practice
with answers
YOU WILL SEE WHAT IT IS WHAT TO DO WITH IT
🎬 Picture this A story or everyday example Read it once. It is the hook the idea hangs on.
💡 Key idea The one sentence that matters If you forget everything else, keep this.
Hello
How each chapter is built
The one example we keep coming back to
What you need on your laptop
Three ways to read this book
A promise about difficulty
4Beyond Core Java
YOU WILL SEE WHAT IT IS WHAT TO DO WITH IT
Revision card Short, fully commented code Type it out. Later, revise from the comments alone.
🤔 Pause and
predict
A question before the answer Cover the answer. Guess. Being wrong here is
useful.
⚠ Watch out A mistake almost everyone
makes
These are also favourite interview questions.
✍ Your turn A tiny task for your laptop Do it. Five minutes of typing beats an hour of
reading.
📌 Remember A one-line takeaway Good for the night before an interview.
💡 K E Y I D E A The revision card method
You studied core Java by reading a topic and then keeping a piece of commented code for it. That
is a good method and this book keeps it. Every important concept ends with a revision card: a
small program where the comments carry the explanation. When you revise in three months, you
can skip the prose and read only the cards.
The one example we keep coming back to
To avoid a new toy example in every chapter, most of the book uses one small imaginary business.
🎬 P I C T U R E T H I S Meet TiffinBox
TiffinBox delivers home-cooked lunch boxes to offices. Customers place an order, pay for it, and a
rider delivers it. Behind the scenes there are jobs to run, like sending an SMS or retrying a failed
payment.
It is small enough to hold in your head and real enough to hit every hard problem: two riders
claiming the same delivery, a customer tapping "Pay" twice, a report over a lakh of orders, an SMS
provider that is down.
The tables we will use, again and again:
TABLE WHAT A ROW MEANS COLUMNS YOU WILL SEE MOST
customers One person who orders id , name , phone , city
orders One lunch order id , customer_id , status , amount , created_at
payments One payment attempt id , order_id , amount , status , idempotency_key
jobs One piece of background work id , type , status , run_at , locked_until
What you need on your laptop
```
Java 21 (run java -version to check)
```
5Beyond Core Java
```
Maven (comes with IntelliJ, or use the ./mvnw file inside a project)
```
Git
```
Docker Desktop (we use it to run PostgreSQL without installing it)
```
```
IntelliJ IDEA Community (free)
```
You do not need all of it on day one. Each chapter tells you what it needs.
Three ways to read this book
IF YOU ARE... DO THIS
Learning for the first
time
Go in order. Parts 1 to 5 build on each other. About 2 hours a day, 5 to 6 weeks.
In a hurry for interviews Chapters 6, 9, 10, 13, 19 first. These are where interviews go deep. Then chapter
25.
Revising Read only the revision cards, the 📌 boxes and the cheat sheet at the end of each
chapter.
⚠ WATC H O U T The trap of only reading
You can read this whole book, nod at every page, and still be unable to write any of it. Reading
builds recognition. Jobs and interviews need recall. So for every revision card: close the book, and
type it from memory. Compare. The gap between the two is exactly what you still need to learn.
A promise about difficulty
```
Some chapters in Part 3 (transactions and locking) and Part 5 Spring transactions) are the hardest
```
ideas in backend work. Senior engineers get them wrong. They are in this book because that is exactly
where good interviewers dig, and where real bugs live.
When a section feels heavy, that is normal. Slow down, run the code, and draw the timeline on paper.
Nobody understands two transactions racing each other by reading about it once.
📌 R E M E M B E R
One idea at a time. Type the code. Guess before you look. That is the whole method.
6Beyond Core Java
C H A P T E R 1 zqzq01_mavenqzqz
Maven
The tool that downloads your libraries, compiles your code, runs your tests and
builds your jar. You will type its commands every single day.
Part 1 · Tools of the trade ⏱ 1.5 hours
I N T H I S C H A P T E R
Why Maven exists
🎬 P I C T U R E T H I S Cooking without a kitchen helper
Suppose you want to make biryani for 20 people. You need rice from one shop, masala from
another, the right brand of ghee, and each of those shops says "oh, for that you also need this
other thing". Then you must cook the steps in the right order, every time, the same way.
```
Now imagine a helper who reads one page of instructions, fetches every ingredient (and the
```
```
ingredients of the ingredients), and cooks in the correct order with one word from you.
```
For Java projects, that helper is Maven, and the page of instructions is a file called pom.xml .
Without Maven you would download .jar files by hand, put them on the classpath, and write long
javac commands. A Spring Boot project needs around 100 jars. Nobody does that by hand.
Maven does three jobs:
Dependencies
downloads the libraries
you name
➜
Build
compile, test, package in a
fixed order
➜
Standard layout
every project looks the
same
The standard folder layout
Every Maven project in the world uses the same folders. Learn it once and you can open any Java repo
and know where things are.
Why Maven exists
The standard folder layout
Reading a pom.xml
The build lifecycle
The commands you will actually use
Two things that confuse everyone
What about Gradle?
Practice
Interview questions
7Beyond Core Java
my-app/
├── pom.xml <- the instructions page
├── mvnw, mvnw.cmd <- "Maven wrapper", a Maven that comes with the project
└── src/
├── main/
│ ├── java/ <- your real code
```
│ └── resources/ <- config files, SQL files (application.yml lives here)
```
└── test/
├── java/ <- your test code
└── resources/ <- files only tests need
target/ <- everything Maven produces. Safe to delete.
💡 K E Y I D E A
src/main is what ships to users. src/test never ships. target is the kitchen waste and the
finished dish together: Maven recreates it whenever you ask.
Reading a pom.xml
Here is a small but complete pom.xml . Read the comments top to bottom.
R E V I S I O N C A R D pom.xml, line by line
<project>
<modelVersion>4.0.0</modelVersion>
<!-- 1. PARENT: "start from this ready-made setup".
Spring Boot's parent picks good versions for ~300 libraries
so you rarely type a version number yourself. -->
<parent>
<groupId>org.springframework.boot</groupId>
<artifactId>spring-boot-starter-parent</artifactId>
<version>3.5.4</version>
</parent>
<!-- 2. COORDINATES: the unique name of YOUR project.
```
groupId = who made it (usually a reversed domain)
```
```
artifactId = what it is called
```
```
version = which release. SNAPSHOT means "still changing". -->
```
<groupId>com.tiffinbox</groupId>
<artifactId>tiffinbox-api</artifactId>
<version>0.1.0-SNAPSHOT</version>
<!-- 3. PROPERTIES: variables you can reuse below. -->
<properties>
<java.version>21</java.version>
</properties>
<!-- 4. DEPENDENCIES: libraries you want. No version needed here,
because the parent already chose one. -->
<dependencies>
<dependency>
<groupId>org.springframework.boot</groupId>
<artifactId>spring-boot-starter-web</artifactId>
</dependency>
8Beyond Core Java
<dependency>
<groupId>org.postgresql</groupId>
<artifactId>postgresql</artifactId>
<scope>runtime</scope> <!-- needed to RUN, not to compile -->
</dependency>
<dependency>
<groupId>org.springframework.boot</groupId>
<artifactId>spring-boot-starter-test</artifactId>
<scope>test</scope> <!-- only for tests, never shipped -->
</dependency>
</dependencies>
<!-- 5. PLUGINS: extra workers that join the build. This one makes
a single runnable jar with everything inside. -->
<build>
<plugins>
<plugin>
<groupId>org.springframework.boot</groupId>
<artifactId>spring-boot-maven-plugin</artifactId>
</plugin>
</plugins>
</build>
</project>
```
Coordinates: how Maven finds a library
```
Every library has three coordinates, like a postal address:
PART EXAMPLE MEANING
groupId org.postgresql The organisation
artifactId postgresql The library
version 42.7.4 The exact release
```
Maven looks for it in Maven Central (a huge public website of jars), downloads it once, and keeps it in a
```
folder on your laptop called the local repository at ~/.m2/repository . The next project that needs the
same jar gets it instantly.
Transitive dependencies
You ask for spring-boot-starter-web . That library needs Tomcat, Jackson, Spring MVC and more. Each
of those needs other things. Maven fetches the whole family tree. These "dependencies of
dependencies" are called transitive dependencies.
✍ YO U R T U R N See the family tree
In any Maven project, run:
./mvnw dependency:tree
Scroll through the output. You asked for a handful of libraries. Count roughly how many you
actually got.
9Beyond Core Java
```
Scopes: when is a library needed?
```
SCOPE AVAILABLE WHENCOMPILING?SHIPPED IN THE FINALJAR? TYPICAL USE
compile
```
(default)
```
Yes Yes Almost everything
runtime No Yes Database drivers
test Only for tests No JUnit, Mockito,
Testcontainers
provided Yes No Things the server already
has
🤔 PAU S E A N D P R E D I C T
The PostgreSQL driver has scope runtime . In your code you write import
```
org.postgresql.Driver; . Will it compile?
```
✅ A N S W E R
No. runtime means the jar is not on the classpath while compiling. That is on purpose: your code should
talk to the database through the standard JDBC interfaces, not through PostgreSQL's own classes. The
driver is only plugged in when the program runs.
The build lifecycle
This is the part people memorise without understanding. Here is the understanding.
Maven has a fixed list of steps called phases. When you ask for one phase, Maven runs every phase
before it too, in order.
validate ➜ compile ➜ test ➜ package ➜ verify ➜ install ➜ deploy
Asking for verify runs everything to its left first.
PHASE WHAT HAPPENS YOU GET
compile src/main/java is compiled .class files in target/classes
test Unit tests run A pass or fail, and reports
package Classes are zipped up target/my-app-0.1.0.jar
verify Integration tests and checks run Confidence the jar works
install Jar is copied to ~/.m2 Other projects on your laptop can use it
deploy Jar is uploaded to a shared server Your team can use it
And one that stands alone:
10Beyond Core Java
clean deletes the target folder. It is not part of the list above, so people usually write mvn clean
verify to start fresh.
⚠ WATC H O U T "It works when I run it in IntelliJ but not with mvn"
IntelliJ compiles in its own way and keeps old files around. When something is strange, run ./mvnw
clean verify from the terminal. That is the build your teammates and the CI server run, so that is
the one that counts.
Who actually does the work? Plugins.
A phase is just a name. The real work is done by plugins attached to phases.
PLUGIN ATTACHED TO JOB
maven-compiler-plugin compile Runs the Java compiler
maven-surefire-plugin test Runs classes named *Test
```
maven-failsafe-plugin verify Runs classes named *IT (integration tests)
```
spring-boot-maven-plugin package Builds the runnable "fat" jar
The commands you will actually use
R E V I S I O N C A R D Maven commands, with what each one really does
./mvnw clean verify # THE command. Fresh build + all tests.
./mvnw test # compile and run unit tests only
```
./mvnw package -DskipTests # build the jar, skip tests (use rarely!)
```
./mvnw test -Dtest=OrderServiceTest # run one test class
./mvnw test -Dtest=OrderServiceTest#rejectsEmptyOrder # run one method
./mvnw spring-boot:run # start a Spring Boot app from source
./mvnw dependency:tree # show every library and why it is there
```
# ./mvnw = the Maven that ships WITH the project (the "wrapper").
```
# Everyone on the team gets the same Maven version.
# mvn = the Maven installed on YOUR laptop. May differ per person.
# Prefer ./mvnw whenever the file exists.
💡 K E Y I D E A Why the wrapper matters
```
"Works on my machine" is often a version problem. The wrapper ( mvnw ) pins the Maven version
```
inside the repo, the same way <java.version> pins the Java version. A new teammate needs only
Java installed, then ./mvnw verify just works.
Two things that confuse everyone
1. Version conflicts
Library A wants jackson 2.15 . Library B wants jackson 2.17 . Only one can be on the classpath.
Maven picks the one nearest to your project in the tree, which is not always the newest.
11Beyond Core Java
Fixes, in order of preference:
```
 Let the Spring Boot parent manage it (it usually already does).
```
 Declare the version you want inside <dependencyManagement> , which says "whenever anyone needs
this library, use this version".
 Add an <exclusions> block to remove the unwanted one.
2. SNAPSHOT versions
1.0.0 is a release: it will never change. 1.0.0-SNAPSHOT means "work in progress" Maven may re-
download it because it can change at any time. Your own project is usually a SNAPSHOT until you
release it.
What about Gradle?
```
Gradle does the same job with a different file ( build.gradle ) written in code instead of XML. It is
```
common in Android. For Spring Boot interviews, Maven knowledge is enough, and every idea in this
```
chapter (dependencies, scopes, lifecycle) exists in Gradle under a similar name.
```
Practice
1 You run ./mvnw package . Which of these phases run: compile , test , verify , install ?
2 A teammate says "I added the dependency but the class is not found when running tests only".
The dependency has <scope>runtime</scope> . Is that the cause?
3 Where do downloaded jars live on your laptop, and what happens if you delete that folder?
4 Your test class is named OrderTests.java . Will Surefire run it by default?
Interview questions
Q What is Maven and why do we use it?
```
A build and dependency tool for Java. It downloads the libraries a project needs (including their own
```
```
dependencies), and builds the project through a fixed lifecycle: compile, test, package and so on. It
```
also gives every project the same folder layout, so any developer can open any project.
Q What is the difference between mvn package and mvn install ?
package builds the jar into the target folder. install does that and then copies the jar into the local
```
repository ( ~/.m2 ), so other projects on the same machine can depend on it.
```
Q What are dependency scopes? Name three.
A scope says when a dependency is needed. compile is the default and is always available. runtime
is not needed to compile but is needed to run, like a JDBC driver. test is only for compiling and
running tests and is never shipped.
Q What is a transitive dependency, and how do you find where one came from?
A library pulled in because one of your direct dependencies needs it. mvn dependency:tree prints the
whole tree, so you can see which direct dependency brought it in.
12Beyond Core Java
Q What does the Spring Boot starter parent give you?
Dependency management, meaning a tested set of versions for hundreds of libraries, so you can
omit version numbers. It also gives sensible plugin configuration and default properties such as the
Java version setting.
Q What is the Maven wrapper?
The mvnw script committed inside the project. It downloads and uses a specific Maven version, so
everyone on the team and the CI server build with the same Maven without installing it.
Cheat sheet · Maven
pom.xml = instructions. Coordinates = groupId + artifactId + version .
Lifecycle order: compile, test, package, verify, install, deploy. Asking for one runs all before it.
clean deletes target . Daily command: ./mvnw clean verify .
```
Scopes: compile (default), runtime (drivers), test JUnit), provided .
```
Jars are cached in ~/.m2/repository .
```
dependency:tree answers "why is this library here?"
```
```
Surefire = unit tests in test . Failsafe = *IT tests in verify .
```
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Draw the lifecycle from memory, in order
Explain what happens, step by step, when you type ./mvnw clean verify
Open any pom.xml and say what each block is for
Explain why a JDBC driver is runtime scope
13Beyond Core Java
C H A P T E R 2 zqzq02_gitqzqz
Git
A time machine for your code, and the way every team in the world shares
work. Ten commands cover 95% of your days.
Part 1 · Tools of the trade ⏱ 1.5 hours
I N T H I S C H A P T E R
Why Git exists
🎬 P I C T U R E T H I S The "final_final_v3" problem
You have seen folders like this:
project_final.zip , project_final_2.zip , project_final_REAL.zip ,
project_final_REAL_fixed.zip
That is a person trying to do version control by hand. It breaks the moment two people edit the
same file, or the moment you ask "what exactly did I change last Tuesday that broke login?"
Git solves this properly. It saves a snapshot of your whole project each time you say so,
remembers who made it and why, and lets many people work in parallel and combine their work.
The one picture you must have in your head
Git has three places where your work can be. Almost every confusion about Git is confusion about
which place something is in.
Working folder
files you are editing ➜
Staging area
"these go in the next
snapshot"
```
➜ Repositorysaved snapshots (commits)
```
git add moves changes right. git commit saves the staged ones as a snapshot.
PLACE WHAT IT IS COMMAND TO MOVE THINGSFORWARD
Working
folder
The real files on disk git add <file>
Staging area Your shopping basket for the next commit git commit -m "..."
Why Git exists
The one picture you must have in your head
```
Branches: working without fear
```
Working with GitHub
Undoing things
.gitignore
Writing commits people respect
Practice
Interview questions
14Beyond Core Java
PLACE WHAT IT IS COMMAND TO MOVE THINGSFORWARD
Repository The history of snapshots, inside the hidden .git
folder
```
git push (to share)
```
💡 K E Y I D E A What a commit really is
A commit is a snapshot of the entire project at one moment, plus a message, an author, a time, and
a pointer to the commit before it. Because each commit points to its parent, the history is a chain. A
commit is identified by a long hash such as 3f9c2ab .
R E V I S I O N C A R D Your first ten minutes with Git
git init # turn this folder into a repository
git status # the most useful command. Run it constantly.
# ... you create Order.java ...
```
git add Order.java # put this file in the basket (staging)
```
git add . # or: put EVERYTHING changed in the basket
git commit -m "Add Order class with total calculation" # save a snapshot
git log --oneline # list snapshots, newest first
# 3f9c2ab Add Order class with total calculation
git diff # what did I change but NOT stage yet?
git diff --staged # what is in the basket, about to be committed?
✍ YO U R T U R N
Make a folder, run git init , create a file, and run git status after every single step above. Read
what it says each time. Git's status messages literally tell you the next command to type.
```
Branches: working without fear
```
🎬 P I C T U R E T H I S Two cooks, one recipe
You run a kitchen with a working biryani recipe. A new cook wants to try adding saffron. You do not
let them experiment in the pot that is feeding customers. They take a copy of the recipe, try it on
the side, and if it tastes good you merge the change into the main recipe.
A branch is that side copy. main is the pot feeding customers.
Technically a branch is tiny: it is just a named pointer to a commit. Creating one copies nothing. That is
why branches in Git are instant and cheap.
```
main: A --- B --- C
```
\
```
feature: D --- E <- your work, safe from main
```
15Beyond Core Java
HEAD is Git's word for "where you are right now". Usually it points at the branch you have checked out.
R E V I S I O N C A R D Branch commands
git branch # list branches. The * marks where you are.
git switch -c add-coupons # create a branch AND move onto it
```
# (older form: git checkout -b add-coupons)
```
# ... edit, add, commit as usual. main is untouched ...
git switch main # go back to main
git merge add-coupons # bring the branch's commits into main
git branch -d add-coupons # delete the branch once merged
Merge and rebase
Both combine work. They differ in what the history looks like afterwards.
GIT MERGE FEATURE GIT REBASE MAIN
What it does Joins two lines of history with a merge
commit
Replays your commits on top of the
latest main
History shape Shows the branching as it happened One straight line
Changes existing
commits?
No Yes. Your commits get new hashes.
Safe on shared
branches?
Yes No. Only rebase commits nobody else
has.
```
Before: After merge: After rebase:
```
```
main: A - B - C A - B - C ------- M A - B - C - D' - E'
```
\ \ /
```
feature: D - E D ------- E
```
⚠ WATC H O U T The golden rule of rebase
Never rebase commits that you have already pushed and that other people may have pulled.
Rebase rewrites those commits into new ones, and now your teammates have the old versions. On
your own unpushed branch, rebase freely.
Merge conflicts
A conflict happens when two branches changed the same lines and Git cannot guess which you want.
It is normal, not an error in your work.
Git marks the file like this:
<<<<<<< HEAD
```
int deliveryFee = 30;
```
=======
```
int deliveryFee = 40;
```
>>>>>>> add-coupons
16Beyond Core Java
To fix: edit the file so it contains what you really want, delete the three marker lines, then git add the
file and git commit . That is all a conflict is.
Working with GitHub
A remote is a copy of the repository on a server. By convention the main one is called origin .
Your laptop
local repo ➜
GitHub
origin ➜
Teammate's laptop
their local repo
push sends your commits up. fetch and pull bring others' commits down.
R E V I S I O N C A R D Remote commands
git clone https://github.com/someone/tiffinbox.git # download a repo
git push -u origin add-coupons # upload this branch for the first time
git push # upload new commits after that
git fetch # download new commits, but DO NOT change my files
git pull # fetch + merge into my current branch
```
# (pull = fetch, then merge)
```
🤔 PAU S E A N D P R E D I C T
Your teammate pushed two commits to main . You run git fetch . You then open the file they
changed. Do you see their changes?
✅ A N S W E R
```
No. fetch only downloads the commits into your repository's memory of the remote ( origin/main ).
```
Your own main branch and your files are untouched. You see the changes after git merge origin/main
or git pull .
The everyday team flow
```
 git switch main then git pull (start from the latest code)
```
```
 git switch -c fix-refund-rounding (one branch per piece of work)
```
 Edit, git add , git commit , in small steps
 git push -u origin fix-refund-rounding
 Open a pull request on GitHub. A teammate reviews it.
 After approval it is merged into main . Delete the branch.
Undoing things
This is where people panic. There is a specific tool for each situation.
I WANT TO... COMMAND SAFE?
Throw away my edits to a file git restore Order.java Loses those edits
17Beyond Core Java
I WANT TO... COMMAND SAFE?
```
Unstage a file (keep the edits) git restore --staged
```
Order.java
Yes
Fix the last commit message git commit --amend Only if not pushed
Undo a commit that is already pushed git revert <hash> Yes. Adds a new "undo"
commit.
Move my branch back, discard
commits
git reset --hard <hash> Destroys work. Only if not
pushed.
Put my half-done work aside for a
moment
git stash , later git stash pop Yes
💡 K E Y I D E A revert versus reset
git revert makes a new commit that does the opposite of an old one. History is kept, so it is safe
for shared branches. git reset moves the branch pointer backwards, as if commits never
happened. That rewrites history, so use it only on work you have not shared.
.gitignore
Some files must never go into Git: build output, IDE settings, and above all secrets.
# .gitignore
target/ # Maven build output
.idea/ # IntelliJ settings
*.class
.env # passwords and API keys. NEVER commit this.
⚠ WATC H O U T Secrets in Git are forever
If you commit a password and then delete it in the next commit, the password is still in the history.
Anyone with the repo can find it. The only real fix is to change the password. Add .env to
.gitignore before your first commit.
Writing commits people respect
Interviewers and teammates read your history. A good history shows how you think.
WEAK STRONG
fix Fix refund rounding for amounts with 3 decimals
changes Reject orders above the daily limit with a 409
```
final Add index on orders(customer_id, created_at)
```
18Beyond Core Java
Rules that work: start with a verb, say what changed and why it matters, and keep one idea per
commit. Ten small commits tell a story. One commit with 6,000 lines tells nothing.
Practice
1 You edited three files. You want only two of them in the next commit. How?
2 You committed to main by mistake. Nothing is pushed. You wanted that commit on a new branch
feature-x . What do you do?
3 A bad commit a1b2c3d was pushed to main two days ago and others have built on top of it. How
do you undo it?
4 What is the difference between git pull and git fetch ?
Interview questions
Q What is the difference between Git and GitHub?
Git is the version control tool that runs on your machine and tracks history. GitHub is a website that
hosts Git repositories and adds collaboration features such as pull requests, reviews and CI.
Q Explain the staging area.
It is a holding area between your working files and the repository. git add puts changes there, and
git commit saves exactly what is staged. It lets you choose which changes go into a commit, so one
commit can stay about one idea.
Q Merge versus rebase. When would you use each?
Merge joins two branches with a merge commit and keeps the true history. Rebase replays my
commits on top of another branch and gives a straight line. I rebase my own local branch to keep it up
to date and tidy, and I merge when combining into a shared branch. I never rebase commits others
already have.
Q What is HEAD?
A pointer to the commit you currently have checked out, normally through a branch name. When you
commit, the branch that HEAD points to moves forward.
Q How do you resolve a merge conflict?
Open the conflicted file, find the <<<<<<< , ======= , >>>>>>> markers, edit the section to the correct
final content, remove the markers, then git add the file and complete the merge with git commit .
Then run the tests.
Q What is git stash for?
It saves my uncommitted changes on a stack and gives me a clean working folder, for example to
switch branches quickly for an urgent fix. git stash pop brings the changes back.
19Beyond Core Java
Cheat sheet · Git
Three places: working folder → staging → repository. add then commit .
A commit = full snapshot + message + parent. A branch = a pointer to a commit.
git status tells you where you are and what to do next.
fetch downloads. pull = fetch + merge. push uploads.
Shared history: undo with revert . Private history: reset or --amend is fine.
Never rebase pushed commits. Never commit secrets.
Small commits, verb-first messages, one idea each.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Draw the three places and name the command that moves between each
Explain merge versus rebase with a small drawing
Say which undo command you would use for a pushed commit, and why
Create a branch, commit on it, merge it, and delete it without looking anything up
20Beyond Core Java
C H A P T E R 3 zqzq03_junitqzqz
Testing with JUnit 5
Tests are how you know your code works today, and how you find out the
moment it stops working tomorrow.
Part 1 · Tools of the trade ⏱ 2 hours
I N T H I S C H A P T E R
Why write tests at all
🎬 P I C T U R E T H I S The mechanic and the test drive
A mechanic fixes your brakes. Do they hand the keys back straight away? A good one takes the
car round the block first. That short drive is a test: a quick check that the thing does what it should,
before a customer finds out the hard way.
Now imagine the mechanic could press a button and have 200 small test drives done in ten
seconds, after every single repair. That is what automated tests give a programmer.
Three honest reasons to test:
 You will break things. Every change risks breaking something that used to work. Tests catch it in
seconds.
 Tests are proof. "It handles two workers racing" is a claim. A passing test that races two threads is
evidence.
 Tests explain the code. A test named rejectsOrderAboveDailyLimit tells the next reader a business
rule without any documentation.
Your first test
Let us test a tiny class.
Why write tests at all
Your first test
The assertions you will use most
Setup and cleanup: the lifecycle
Running one test with many inputs
Unit tests and integration tests
```
Mocking: testing a class that needs other classes
```
What makes a test good
Practice
Interview questions
21Beyond Core Java
```
public class PriceCalculator {
```
// Delivery is free for orders of 300 or more, otherwise 40.
```
public int total(int foodAmount) {
```
```
if (foodAmount < 0) throw new IllegalArgumentException("negative amount");
```
```
int delivery = foodAmount >= 300 ? 0 : 40;
```
```
return foodAmount + delivery;
```
```
}
```
```
}
```
R E V I S I O N C A R D A JUnit 5 test, fully explained
```
import org.junit.jupiter.api.Test;
```
```
import static org.junit.jupiter.api.Assertions.*;
```
// Test classes live in src/test/java, in the SAME package as the class
// they test. The name ends with "Test" so Maven finds it.
```
class PriceCalculatorTest {
```
// @Test marks a method as one test. No "public", no "static" needed.
@Test
```
void addsDeliveryFeeBelow300() {
```
// ARRANGE: set up what you need
```
PriceCalculator calculator = new PriceCalculator();
```
// ACT: do the ONE thing you are testing
```
int total = calculator.total(250);
```
```
// ASSERT: check the result. (expected, actual) in that order.
```
```
assertEquals(290, total);
```
```
}
```
@Test
```
void deliveryIsFreeAtExactly300() { // the boundary! Always test it.
```
```
assertEquals(300, new PriceCalculator().total(300));
```
```
}
```
@Test
```
void rejectsNegativeAmounts() {
```
// assertThrows runs the code and PASSES only if it throws this type.
```
IllegalArgumentException error = assertThrows(
```
IllegalArgumentException.class,
```
() -> new PriceCalculator().total(-5));
```
```
assertEquals("negative amount", error.getMessage());
```
```
}
```
```
}
```
💡 K E Y I D E A Arrange, Act, Assert
Every good test has these three parts, in this order. If you cannot point at the single line that is the
"act", the test is doing too much.
Run it with ./mvnw test , or click the green arrow next to the class in IntelliJ.
What a failure looks like
Change >= 300 to > 300 in the calculator and run again:
22Beyond Core Java
PriceCalculatorTest.deliveryIsFreeAtExactly300
```
expected: <300> but was: <340>
```
Read that carefully. JUnit tells you which test failed, what it expected, and what it got. A boundary bug
that would have cost real customers money was caught in one second.
📌 R E M E M B E R
Most bugs live at the edges: zero, one, the exact limit, empty, null, negative. Test the edges first.
The assertions you will use most
ASSERTION PASSES WHEN
```
assertEquals(expected, actual) The two are equal (uses equals )
```
```
assertTrue(condition) / assertFalse(condition) The condition is true / false
```
```
assertNull(x) / assertNotNull(x) x is / is not null
```
```
assertThrows(Type.class, () -> code) The code throws that exception type
```
```
assertAll(() -> ..., () -> ...) All checks pass, and it reports every failure, not just
```
the first
```
assertTimeout(Duration.ofSeconds(2), () ->
```
```
code)
```
The code finishes within the time
Many projects also use AssertJ, which comes with Spring Boot's test starter and reads like a sentence:
```
import static org.assertj.core.api.Assertions.assertThat;
```
```
assertThat(total).isEqualTo(290);
```
```
assertThat(names).hasSize(3).contains("Asha").doesNotContain("Ravi");
```
```
assertThat(order.getStatus()).isEqualTo(Status.PAID);
```
Setup and cleanup: the lifecycle
When several tests need the same starting state, JUnit can prepare it for you.
R E V I S I O N C A R D Lifecycle annotations
```
import org.junit.jupiter.api.*;
```
```
class OrderServiceTest {
```
```
private OrderService service;
```
@BeforeAll // ONCE before all tests. Must be static.
```
static void startOnce() { System.out.println("expensive setup, once"); }
```
@BeforeEach // before EVERY test: a fresh object each time
```
void setUp() { service = new OrderService(); }
```
23Beyond Core Java
```
@Test void firstTest() { /* uses a brand new service */ }
```
```
@Test void secondTest() { /* also a brand new service */ }
```
@AfterEach // after EVERY test: clean up
```
void tearDown() { }
```
@AfterAll // ONCE at the very end. Must be static.
```
static void stopOnce() { }
```
```
}
```
// Order of calls:
// BeforeAll, [BeforeEach, test, AfterEach], [BeforeEach, test, AfterEach], AfterAll
⚠ WATC H O U T Tests must not depend on each other
JUnit creates a new instance of the test class for every test method, and does not promise the
order tests run in. If secondTest only passes when firstTest ran before it, you have a hidden bug
in your tests. Each test must set up everything it needs.
Running one test with many inputs
Copy-pasting the same test with different numbers is boring and hides the pattern. Use a
parameterized test.
R E V I S I O N C A R D Parameterized tests
```
import org.junit.jupiter.params.ParameterizedTest;
```
```
import org.junit.jupiter.params.provider.CsvSource;
```
```
class PriceCalculatorTableTest {
```
// Each line is one run: foodAmount, expectedTotal
@ParameterizedTest
```
@CsvSource({
```
"0, 40", // nothing ordered, still a fee
"299, 339", // just below the limit
"300, 300", // exactly the limit: free
"1000, 1000"
```
})
```
```
void calculatesTotal(int foodAmount, int expectedTotal) {
```
```
assertEquals(expectedTotal, new PriceCalculator().total(foodAmount));
```
```
}
```
```
}
```
// JUnit reports 4 separate results, so you see exactly which row failed.
```
Other useful ones: @ValueSource(ints = {1, 2, 3}) for a single argument, and @RepeatedTest(50) to
```
run the same test many times, which is handy for code that involves randomness.
📝 S I D E N OT E A small truth about test counts
```
@RepeatedTest(50) makes the test report say "50 tests run", but you wrote one test method. So
```
"tests run" in a build report can be much bigger than the number of test methods you wrote. When
you describe your own project, count the methods.
24Beyond Core Java
Unit tests and integration tests
UNIT TEST INTEGRATION TEST
Tests One class, alone Several parts working together
Uses a real database? No Often yes
Speed Milliseconds Seconds
Catches Logic mistakes Wiring, SQL and configuration mistakes
How many? Lots Fewer, for the important flows
You need both. A unit test proves your price maths. Only an integration test proves your SQL query
really works on PostgreSQL. We come back to integration tests in chapter 21.
```
Mocking: testing a class that needs other classes
```
🎬 P I C T U R E T H I S The stunt double
An actor needs to film a scene where another character falls off a horse. They do not use the real
lead actor for that. They use a stunt double who looks the part and does exactly what the scene
requires.
A mock is a stunt double for a class. When you test OrderService , you do not want a real payment
gateway charging real money. You hand it a fake PaymentGateway and tell the fake what to answer.
R E V I S I O N C A R D Mockito in one screen
```
import org.junit.jupiter.api.Test;
```
```
import org.junit.jupiter.api.extension.ExtendWith;
```
```
import org.mockito.InjectMocks;
```
```
import org.mockito.Mock;
```
```
import org.mockito.junit.jupiter.MockitoExtension;
```
```
import static org.mockito.Mockito.*;
```
```
import static org.junit.jupiter.api.Assertions.*;
```
```
@ExtendWith(MockitoExtension.class) // switches Mockito on for this class
```
```
class OrderServiceTest {
```
```
@Mock PaymentGateway gateway; // a fake. Every method returns
```
// null / 0 / false until told otherwise.
```
@InjectMocks OrderService service; // the REAL class under test, built
```
// with the fake passed in.
@Test
```
void marksOrderPaidWhenChargeSucceeds() {
```
```
// "when someone calls charge(500), answer true"
```
```
when(gateway.charge(500)).thenReturn(true);
```
```
Order order = service.placeOrder(500);
```
```
assertEquals(Status.PAID, order.getStatus());
```
```
verify(gateway).charge(500); // prove the service really called it,
```
25Beyond Core Java
```
} // exactly once, with 500
```
@Test
```
void doesNotChargeForAnEmptyOrder() {
```
```
assertThrows(IllegalArgumentException.class, () -> service.placeOrder(0));
```
```
verify(gateway, never()).charge(anyInt()); // gateway never touched
```
```
}
```
```
}
```
⚠ WATC H O U T Do not mock everything
A test that mocks every collaborator only checks that your code calls the methods you told it to
call. It can pass while the real system is broken. Mock things that are slow, external or costly
```
(payment gateways, SMS, other companies' APIs). For your own database, prefer a real one in an
```
integration test.
What makes a test good
QUALITY MEANING
Fast You will only run tests often if they are quick
Independent Passes alone, and in any order
Repeatable Same result every run, on every machine
Clear name rejectsOrderWhenRestaurantIsClosed , not test7
One reason to fail When it goes red, you know what broke
✍ YO U R T U R N
Write a class CouponValidator with one rule: a coupon code must be exactly 8 characters, all
uppercase letters or digits. Before writing the class, write four tests for it: a valid code, too short,
lowercase, and null . Then write the class until they pass. Writing the test first is called test-
driven development, and it is the fastest way to feel why tests help.
Practice
1 What is wrong with this test?
@Test
```
void testOrder() {
```
```
Order o = service.create(500);
```
```
assertEquals(o.getTotal(), 540);
```
```
}
```
2 A test passes when run alone but fails when the whole class runs. Name the most likely cause.
3 You need to test that sendSms is called exactly once when an order is delivered, without sending a
real SMS. Which tool and which call?
26Beyond Core Java
4 Why must @BeforeAll methods be static ?
Interview questions
Q What is the difference between a unit test and an integration test?
A unit test checks one class in isolation, with its collaborators replaced by fakes, and runs in
milliseconds. An integration test checks several real parts together, such as a service with a real
database, and is slower. Unit tests catch logic errors. Integration tests catch wiring, configuration and
query errors.
Q What do @BeforeEach and @BeforeAll do?
@BeforeEach runs before every test method and is used to build fresh objects. @BeforeAll runs once
before all tests in the class, must be static, and is for expensive setup such as starting a container.
Q What is mocking, and when should you avoid it?
Replacing a real dependency with a fake that returns what you tell it, so you can test a class alone.
Avoid it for things you can run for real cheaply, such as your own database in a container, because
heavily mocked tests can pass while the real integration is broken.
```
Q What is the difference between when(...).thenReturn(...) and verify(...) ?
```
when sets up what a mock should answer, before the code runs. verify checks afterwards that the
code called the mock in the expected way.
Q How do you test that a method throws an exception?
```
With assertThrows(ExpectedType.class, () -> methodCall()) . It returns the exception, so I can also
```
assert on its message.
Q What is a parameterized test?
One test method that runs several times with different inputs, supplied by an annotation like
@CsvSource or @ValueSource . It avoids copy-pasted tests and reports each input as its own result.
Cheat sheet · JUnit 5 and Mockito
```
Test = Arrange, Act, Assert. One behaviour per test. Name it like a sentence.
```
```
assertEquals(expected, actual) . Expected comes first.
```
```
assertThrows(Type.class, () -> ...) for exceptions.
```
@BeforeEach = fresh state per test. @BeforeAll = once, static.
@ParameterizedTest + @CsvSource for a table of inputs.
```
Mockito: @Mock fake, @InjectMocks real, when(...).thenReturn(...) , verify(...) .
```
Mock what is external or slow. Use the real thing for your own database.
Test the edges: 0, 1, the exact limit, empty, null, negative.
27Beyond Core Java
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Write a test with arrange, act and assert from a blank file
Explain why tests must not depend on order
Say when you would mock and when you would not
Explain what a "passing test" does and does not prove
28Beyond Core Java
C H A P T E R 4 zqzq04_dockerqzqz
Docker
"It works on my machine" stops being a problem when you can ship the
machine. That is Docker in one sentence.
Part 1 · Tools of the trade ⏱ 2 hours
I N T H I S C H A P T E R
The problem Docker solves
🎬 P I C T U R E T H I S The tiffin box itself
A home cook makes dal, rice and sabzi. If she sent them loose, the delivery would be a disaster. So
everything goes into a tiffin box: sealed compartments, standard size, stackable. The rider does
not care what is inside. Any rider can carry any tiffin on any bike.
A container is a tiffin box for software. Your app, the exact Java version, the libraries and the
settings all go inside one sealed box. Any computer with Docker can run that box, and it behaves
the same everywhere.
Before Docker, setting up a project meant: install Java 21, install PostgreSQL 16, create a database, set a
password, hope your versions match your teammate's. With Docker, it is one command.
Four words to learn
Dockerfile
the recipe ➜
Image
the packed, sealed box ➜
Container
a running box ➜
Registry
a shop of images Docker
```
Hub)
```
docker build turns a Dockerfile into an image. docker run turns an image into a container.
WORD WHAT IT IS JAVA COMPARISON
Image A read-only package: files + how to start A class
Container A running instance of an image An object created from the class
Dockerfile Text file with steps to build an image The source code
Registry A server that stores images Maven Central, but for images
The problem Docker solves
Four words to learn
Running PostgreSQL in ten seconds
Writing a Dockerfile for a Spring Boot app
Docker Compose: several containers together
Where you will meet Docker again
Practice
Interview questions
29Beyond Core Java
💡 K E Y I D E A
One image, many containers. Just like one class, many objects. Deleting a container does not
delete the image.
Container versus virtual machine
A virtual machine carries a whole operating system, so it is gigabytes and takes a minute to boot. A
container shares the host's operating system kernel and only carries your app and its files. It is
megabytes and starts in about a second.
Running PostgreSQL in ten seconds
This is the most useful thing Docker will do for you as a learner.
R E V I S I O N C A R D Run a database without installing it
docker run --name tiffin-db \
-e POSTGRES_PASSWORD=secret \
-e POSTGRES_DB=tiffinbox \
-p 5432:5432 \
-d \
```
postgres:16
```
# What each piece means:
# --name tiffin-db a name, so you can refer to this container later
# -e KEY=value sets an environment variable inside the container
# POSTGRES_DB create this database on first start
# -p 5432:5432 laptop port 5432 -> container port 5432
# -d detached: run in the background
```
# postgres:16 image name : tag (the version)
```
docker ps # list running containers
docker logs tiffin-db # see what the database printed
docker exec -it tiffin-db psql -U postgres -d tiffinbox # open a SQL shell inside
```
docker stop tiffin-db # stop it (data is kept)
```
docker start tiffin-db # start the same container again
```
docker rm tiffin-db # delete the container (data is LOST...)
```
✍ YO U R T U R N
Run the first command, then the docker exec line. You are now inside PostgreSQL. Type select
```
version(); and press Enter. Type \q to leave. You will use this exact setup for all of Part 3.
```
```
Ports: the most common confusion
```
A container has its own private network. Nothing outside can reach it unless you publish a port.
-p 5432:5432 reads as -p hostPort:containerPort . "When something connects to port 5432 on my
laptop, send it to port 5432 inside the container."
30Beyond Core Java
🤔 PAU S E A N D P R E D I C T
You start a second PostgreSQL with -p 5433:5432 . From your laptop, which port do you connect
to? And which port is PostgreSQL listening on inside the container?
✅ A N S W E R
You connect to 5433 on your laptop. Inside the container PostgreSQL still listens on 5432, the same as
always. The left number is yours to choose. The right number is whatever the software inside uses.
```
Volumes: where data survives
```
A container's files disappear when the container is deleted. For a database that is terrible. A volume is a
folder managed by Docker that lives outside the container.
docker run --name tiffin-db -v tiffin-data:/var/lib/postgresql/data ... postgres:16
# └ volume name └ where PostgreSQL keeps its files
Now you can delete and recreate the container, and the data is still there in tiffin-data .
Writing a Dockerfile for a Spring Boot app
R E V I S I O N C A R D A two-stage Dockerfile
# ---------- Stage 1: BUILD. A big image with Maven and a full JDK. ----------
FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /app
# Copy pom.xml FIRST and download dependencies.
# Docker caches each step. If pom.xml did not change, this slow step
# is skipped next time, even when your Java code changed.
COPY pom.xml .
RUN mvn -q dependency:go-offline
COPY src ./src
RUN mvn -q package -DskipTests # produces target/*.jar
# ---------- Stage 2: RUN. A small image with only a Java runtime. ----------
FROM eclipse-temurin:21-jre-alpine
WORKDIR /app
# Take ONLY the jar from stage 1. Maven and the source code are left behind.
COPY --from=build /app/target/*.jar app.jar
# Do not run as root. If someone breaks into the app, they get less power.
RUN adduser -D appuser
USER appuser
EXPOSE 8080 # documentation: "this app uses 8080"
ENTRYPOINT ["java", "-jar", "app.jar"] # the command the container runs
Build and run it:
31Beyond Core Java
docker build -t tiffinbox-api . # -t gives the image a name
docker run -p 8080:8080 tiffinbox-api
💡 K E Y I D E A Why two stages
The build needs Maven and a full JDK, about 500 MB. Running needs only a JRE and one jar. A
multi-stage build uses the big image to build, then copies just the jar into a small image. The final
image is smaller, starts faster, and has less software inside that could have security holes.
Layers and the build cache
Each instruction in a Dockerfile creates a layer. Docker reuses a layer if that step and everything above
it is unchanged.
So the order matters: put things that change rarely near the top. Dependencies change rarely, so they
come before the source code. Get this wrong and every one-line code change re-downloads the
internet.
Docker Compose: several containers together
A real app is at least two containers: the app and its database. Typing two long docker run commands
every time is painful. Compose describes them all in one file.
R E V I S I O N C A R D docker-compose.yml
```
services:
```
```
db: # service name = hostname on the network
```
```
image: postgres:16
```
```
environment:
```
```
POSTGRES_DB: tiffinbox
```
```
POSTGRES_PASSWORD: ${DB_PASSWORD:-secret} # from .env, default "secret"
```
```
volumes:
```
- tiffin-data:/var/lib/postgresql/data # keep the data
```
healthcheck: # "is the database ready yet?"
```
```
test: ["CMD-SHELL", "pg_isready -U postgres"]
```
```
interval: 5s
```
```
retries: 10
```
```
api:
```
```
build: . # build the image from our Dockerfile
```
```
ports:
```
- "8080:8080"
```
environment:
```
# NOTE the hostname: "db", not "localhost".
```
SPRING_DATASOURCE_URL: jdbc:postgresql://db:5432/tiffinbox
```
```
SPRING_DATASOURCE_PASSWORD: ${DB_PASSWORD:-secret}
```
```
depends_on:
```
```
db:
```
```
condition: service_healthy # wait until the healthcheck passes
```
```
volumes:
```
tiffin-data:
32Beyond Core Java
docker compose up --build # build images and start everything
docker compose up -d # start in the background
docker compose logs -f api # follow the app's logs
```
docker compose down # stop and remove containers (data kept)
```
```
docker compose down -v # ... and delete the volumes too (data gone)
```
⚠ WATC H O U T "localhost" inside a container means the container itself
Inside the api container, localhost is the api container. The database is a different container.
Compose puts all services on one private network where each can be reached by its service
name. So the app connects to db:5432 . Using localhost:5432 there is the single most common
Compose mistake.
⚠ WATC H O U T "depends_on" alone does not wait for readiness
Plain depends_on: [db] only waits for the database container to start, not for PostgreSQL to be
ready to accept connections. The app may start first and crash. The fix is the healthcheck plus
```
condition: service_healthy shown above.
```
Where you will meet Docker again
```
Testcontainers (chapter 21 starts a real PostgreSQL in Docker for your tests and throws it away
```
afterwards.
```
CI (chapter 23 builds your image on every push to check it still builds.
```
```
Deployment: most hosting platforms run your image as it is.
```
Practice
1 You run docker run -p 9000:8080 my-app . Which URL opens the app from your browser?
2 You changed one line in a Java file and rebuilt the image. The build spent two minutes
downloading dependencies again. What is probably wrong with the Dockerfile?
3 After docker compose down and docker compose up , is your database data still there?
4 Your Spring Boot app in Compose logs "Connection refused: localhost:5432". The database
container is running. What is the fix?
Interview questions
Q What is the difference between an image and a container?
An image is a read-only package containing the application and everything it needs. A container is a
running instance of an image, with its own writable layer, processes and network. Many containers
can run from one image.
33Beyond Core Java
Q How is a container different from a virtual machine?
A virtual machine includes a full guest operating system on virtual hardware. A container shares the
host kernel and isolates only the process and its files. Containers are therefore much smaller and
start in about a second.
Q What is a multi-stage build and why use it?
A Dockerfile with more than one FROM . An early stage has the build tools and produces the artifact.
The final stage copies only that artifact into a small runtime image. The result is smaller and contains
no build tools or source code.
Q What is a Docker volume?
Storage managed by Docker that lives outside a container's own filesystem. Data in a volume
survives when the container is removed, so it is used for databases and uploaded files.
Q What does Docker Compose do?
It defines and runs a set of containers from one YAML file: images, ports, environment variables,
volumes and start order. One command brings the whole stack up on a shared network where
services find each other by name.
Q How do containers in Compose talk to each other?
Compose creates a network and registers each service name as a hostname. A service connects to
another using that name and the container's internal port, for example db:5432 .
Cheat sheet · Docker
Dockerfile → image → container. Image is like a class, container like an object.
-p host:container publishes a port. -e sets env vars. -d runs in background. -v name:/path
keeps data.
Multi-stage build: big image to build, small image to run.
Order Dockerfile steps from "changes rarely" to "changes often" for cache.
```
Compose: services reach each other by service name, never localhost .
```
depends_on + healthcheck + condition: service_healthy to wait for readiness.
compose down keeps data. compose down -v deletes it.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Start PostgreSQL in Docker and open a SQL shell in it
Explain -p 5433:5432 to someone
Write a two-stage Dockerfile for a jar from memory
Explain why localhost fails between two Compose services
34Beyond Core Java
C H A P T E R 5 zqzq05_modern_javaqzqz
```
Modern Java (17 to 21)
```
Java changed a lot after the version most tutorials teach. Records, sealed types
and pattern matching cut your code in half, and real projects use them
everywhere.
Part 2 · Java beyond the basics ⏱ 2.5 hours
I N T H I S C H A P T E R
Why this chapter exists
If you learned Java from older material, you learned Java 8. That is like learning to drive on a 2010 car:
everything still works, but nobody told you about the reverse camera.
Modern projects are written in Java 17 or 21. When you open one you will see record , sealed , var ,
switch with arrows, and strings in triple quotes. None of it is hard. It is just new. This chapter gets you
fluent in an afternoon.
```
var: let the compiler write the type
```
// Before
```
Map<String, List<Order>> ordersByCity = new HashMap<String, List<Order>>();
```
// With var: the compiler works out the type from the right-hand side
```
var ordersByCity = new HashMap<String, List<Order>>();
```
var is not dynamic typing. The variable still has one fixed type, decided at compile time. You just did
not have to type it.
RULE EXAMPLE
Only for local variables Not for fields, parameters or return types
```
Must be initialised on the same line var x; does not compile
```
```
The type never changes var n = 5; n = "five"; does not compile
```
Why this chapter exists
```
var: let the compiler write the type
```
```
Records: data classes without the boilerplate
```
Sealed types: a closed list of possibilities
Pattern matching: test and unpack in one step
Text blocks: readable multi-line strings
```
Optional: saying "maybe nothing" out loud
```
Streams in ten minutes
```
BigDecimal: the only correct type for money
```
Immutable collections
Practice
Interview questions
35Beyond Core Java
💡 K E Y I D E A When to use var
```
Use it when the type is obvious from the right side ( var orders = new ArrayList<Order>() ). Avoid
```
```
it when the reader would have to guess ( var result = service.process(x) ). Code is read far more
```
often than it is written.
```
Records: data classes without the boilerplate
```
🎬 P I C T U R E T H I S The form you fill in triplicate
To make a simple class holding a name and an amount in old Java, you wrote: two fields, a
constructor, two getters, equals , hashCode and toString . About 40 lines to say "this thing has a
name and an amount". And if you added a field and forgot to update equals , you had a silent bug.
A record says it in one line, and the compiler writes the rest correctly, every time.
R E V I S I O N C A R D Records
// One line. The compiler generates:
// - private final fields amount, currency
```
// - a constructor new Money(amount, currency)
```
```
// - accessors amount() currency() <- no "get" prefix!
```
// - equals and hashCode based on ALL fields
// - toString Money[amount=10.50, currency=INR]
```
record Money(BigDecimal amount, String currency) {
```
// COMPACT CONSTRUCTOR: runs before the fields are assigned.
// No parameter list, no "this.amount = amount". Just validation.
```
Money {
```
```
Objects.requireNonNull(amount);
```
```
if (amount.signum() < 0) throw new IllegalArgumentException("negative");
```
```
}
```
// You can add normal methods.
```
Money plus(Money other) {
```
// Records are IMMUTABLE: no setters. To "change" one, make a new one.
```
return new Money(amount.add(other.amount), currency);
```
```
}
```
```
}
```
```
var a = new Money(new BigDecimal("10.50"), "INR");
```
```
var b = new Money(new BigDecimal("10.50"), "INR");
```
```
System.out.println(a); // Money[amount=10.50, currency=INR]
```
```
System.out.println(a.equals(b)); // true <- same VALUES, so equal
```
```
System.out.println(a == b); // false <- still two different objects
```
```
System.out.println(a.plus(b).amount()); // 21.00
```
Where records shine:
```
DTOs: the objects that carry data in and out of your REST API
```
Value objects: Money , DateRange , Coordinates
Small results: returning two things from a method without inventing a class
36Beyond Core Java
Where records do not fit: JPA entities. An entity must be mutable and needs a no-argument constructor,
and a record is neither. More on that in chapter 17.
⚠ WATC H O U T A record is shallowly immutable
```
record Order(List<String> items) has a final field, but the list inside can still be changed by
```
```
anyone holding it. If that matters, copy it in the compact constructor: items = List.copyOf(items);
```
Sealed types: a closed list of possibilities
Sometimes a thing can be exactly one of a few known kinds. A payment attempt either succeeded, was
declined, or timed out. Nothing else.
In old Java you might use an interface, but then anyone anywhere could add a fourth implementation
and your code would not know. A sealed interface says: "these are the only implementations, full stop".
```
sealed interface PaymentResult permits Success, Declined, Timeout {}
```
```
record Success(String txnId) implements PaymentResult {}
```
```
record Declined(String reason) implements PaymentResult {}
```
```
record Timeout(int seconds) implements PaymentResult {}
```
Why bother? Because now the compiler knows the full list, and that makes the next feature possible.
Pattern matching: test and unpack in one step
instanceof, the modern way
// Before: test, then cast, then use. Three steps and a repeated type name.
```
if (obj instanceof String) {
```
```
String s = (String) obj;
```
```
System.out.println(s.length());
```
```
}
```
// Now: test and bind a variable in one go.
```
if (obj instanceof String s && !s.isBlank()) {
```
```
System.out.println(s.length()); // s is already a String here
```
```
}
```
switch that understands types
R E V I S I O N C A R D Sealed types + pattern-matching switch
```
static String describe(PaymentResult result) {
```
// This switch is an EXPRESSION: it produces a value, hence "return switch".
```
return switch (result) {
```
// "If it is a Success, call it s." No cast needed.
```
case Success s -> "Paid, txn " + s.txnId();
```
```
case Declined d -> "Declined: " + d.reason();
```
37Beyond Core Java
```
// A GUARD ("when") adds a condition to a case.
```
```
case Timeout t when t.seconds() > 30 -> "Gave up after " + t.seconds() + "s";
```
```
case Timeout t -> "Slow, retrying";
```
// NO default branch! Because PaymentResult is sealed, the compiler
// can see that every possibility is covered.
```
};
```
```
}
```
```
describe(new Success("T1")); // Paid, txn T1
```
```
describe(new Timeout(45)); // Gave up after 45s
```
```
describe(new Timeout(5)); // Slow, retrying
```
💡 K E Y I D E A The real payoff: the compiler becomes your reviewer
```
Next month someone adds record Refunded(...) implements PaymentResult . Every switch over
```
PaymentResult that lacks a Refunded case stops compiling. The compiler hands you a list of every
place you must update. With an old if / else if chain, you would find those places in
production.
🤔 PAU S E A N D P R E D I C T
In the switch above, swap the two Timeout cases so the plain case Timeout t comes first. What
happens?
✅ A N S W E R
It does not compile. The plain Timeout t case matches every Timeout, so the guarded case below it
could never run. Java reports that the second label is "dominated" by the first. Put the more specific case
first.
switch expressions on plain values
The arrow form also fixes the oldest bug in Java, the forgotten break :
```
String label = switch (status) {
```
```
case PENDING, RETRYING -> "In progress"; // several values, one branch
```
```
case DELIVERED -> "Done";
```
```
case DEAD -> "Failed";
```
```
}; // no break, no fall-through, and it must cover every enum value
```
38Beyond Core Java
Text blocks: readable multi-line strings
// Before: quotes, plus signs and \n everywhere
String sql = "SELECT id, amount\n" +
"FROM orders\n" +
```
"WHERE status = 'PAID'\n";
```
// Text block: three double quotes. What you see is what you get.
String sql = """
SELECT id, amount
FROM orders
WHERE status = 'PAID'
```
""";
```
The indentation shared by all lines is removed automatically, so the result starts at SELECT with no
leading spaces. You will see text blocks constantly for SQL queries and JSON in tests.
```
Optional: saying "maybe nothing" out loud
```
null is dangerous because nothing in a method's signature warns you it can happen. Optional<T> is a
box that either holds a value or is empty, and it forces the caller to deal with both.
R E V I S I O N C A R D Optional, the right and wrong way
// A repository method that might find nothing says so in its type.
```
Optional<Customer> found = repository.findByPhone("98260...");
```
// GOOD: say what to do in each case
```
String name = found.map(Customer::name) // if present, transform it
```
```
.orElse("Guest"); // if empty, use this
```
```
Customer c = found.orElseThrow( // or fail loudly and clearly
```
```
() -> new NotFoundException("No customer with that phone"));
```
```
found.ifPresent(cust -> sendWelcomeSms(cust)); // do something only if present
```
```
// BAD: this is just a null check with extra steps, and get() can throw
```
```
if (found.isPresent()) { Customer x = found.get(); }
```
// RULES OF THUMB
// - Use Optional as a RETURN type for "might not exist".
// - Do NOT use it for fields or method parameters.
// - Never return null from a method whose return type is Optional.
Streams in ten minutes
You met streams in core Java. Here are the handful of operations that cover most real code, on one
example.
R E V I S I O N C A R D The stream operations you actually use
```
record Order(String customer, String city, int amount) {}
```
39Beyond Core Java
```
List<Order> orders = List.of(
```
```
new Order("Asha", "Indore", 250),
```
```
new Order("Ravi", "Bhopal", 900),
```
```
new Order("Asha", "Indore", 400),
```
```
new Order("Meera", "Indore", 120));
```
// filter -> keep some. map -> transform each. Then collect the result.
```
List<String> bigSpenders = orders.stream()
```
```
.filter(o -> o.amount() >= 200) // keep orders of 200+
```
```
.map(Order::customer) // Order -> String
```
```
.distinct() // drop duplicates
```
```
.sorted()
```
```
.toList(); // [Asha, Ravi]
```
```
int revenue = orders.stream().mapToInt(Order::amount).sum(); // 1670
```
// groupingBy: the SQL "GROUP BY" of Java
```
Map<String, Integer> revenueByCity = orders.stream()
```
```
.collect(Collectors.groupingBy(
```
```
Order::city, // the key
```
```
Collectors.summingInt(Order::amount))); // what to do per group
```
```
// {Bhopal=900, Indore=770}
```
```
String top = orders.stream()
```
```
.max(Comparator.comparingInt(Order::amount)) // returns Optional<Order>
```
```
.map(Order::customer)
```
```
.orElse("nobody"); // Ravi
```
⚠ WATC H O U T Streams are lazy and single-use
```
Nothing runs until the terminal operation ( toList , sum , collect , forEach ). And once a stream
```
has been used, it is finished. Calling a second terminal operation on the same stream throws
IllegalStateException .
```
BigDecimal: the only correct type for money
```
🤔 PAU S E A N D P R E D I C T
What does this print?
```
System.out.println(0.1 + 0.2);
```
✅ A N S W E R
0.30000000000000004 . A double stores numbers in binary, and 0.1 cannot be written exactly in binary,
the same way 1/3 cannot be written exactly in decimal. The tiny error is harmless for physics and fatal for
money. Add up a lakh of payments this way and your books do not balance.
💡 K E Y I D E A
For money, never use double or float . Use BigDecimal , or store the amount in paise as a long .
40Beyond Core Java
R E V I S I O N C A R D BigDecimal: the four traps
// TRAP 1: build it from a STRING, never from a double.
```
new BigDecimal("0.1"); // exactly 0.1
```
```
new BigDecimal(0.1); // 0.1000000000000000055511151231257827... (!!)
```
```
// TRAP 2: BigDecimal is immutable. add() returns a NEW object.
```
```
BigDecimal total = new BigDecimal("0.1");
```
```
total.add(new BigDecimal("0.2")); // result thrown away! total is still 0.1
```
```
total = total.add(new BigDecimal("0.2")); // correct: 0.3
```
```
// TRAP 3: equals() compares the number AND the scale (digits after the point).
```
```
new BigDecimal("10.5").equals(new BigDecimal("10.50")); // false (!!)
```
```
new BigDecimal("10.5").compareTo(new BigDecimal("10.50")); // 0 -> equal in value
```
```
// So: to ask "is this the same amount?" always use compareTo(...) == 0.
```
// Consequence: a HashSet holding 10.5 and 10.50 has size 2.
// TRAP 4: division needs a scale and a rounding rule.
```
new BigDecimal("100").divide(new BigDecimal("3"));
```
// -> ArithmeticException: Non-terminating decimal expansion
```
new BigDecimal("100").divide(new BigDecimal("3"), 2, RoundingMode.HALF_UP); // 33.33
```
📌 R E M E M B E R
Money rule: String in, compareTo to compare, always say how to round.
Immutable collections
```
List<String> cities = List.of("Indore", "Bhopal"); // cannot be changed
```
```
cities.add("Pune"); // throws UnsupportedOperationException
```
```
List<String> copy = List.copyOf(someMutableList); // a safe, unchangeable copy
```
Immutable objects cannot be corrupted by another thread or another method. The next chapter shows
why that matters so much.
Practice
1 Will this compile? If not, why?
```
record Point(int x, int y) {}
```
```
Point p = new Point(1, 2);
```
```
p.x = 5;
```
```
2 Set<BigDecimal> set = new HashSet<>(); You add new BigDecimal("2.0") and new
```
```
BigDecimal("2.00") . What is set.size() ?
```
```
3 A method has return type Optional<Customer> . A junior writes return null; when nothing is
```
found. What is wrong?
4 You add a new record Refunded to a sealed interface used in twelve switch expressions that have
no default . What happens when you compile?
41Beyond Core Java
5 Rewrite as a switch expression:
```
String msg;
```
```
if (code == 200) msg = "OK";
```
```
else if (code == 404) msg = "Not found";
```
```
else msg = "Other";
```
Interview questions
Q What is a record and when would you use one?
A compact class for immutable data. From one line the compiler generates final fields, a constructor,
accessors, equals , hashCode and toString . I use records for DTOs, value objects and small return
types. I do not use them for JPA entities, which must be mutable and have a no-argument
constructor.
Q What is a sealed interface and what does it give you?
An interface that lists exactly which types may implement it. Because the set is closed, a switch over
it can be checked by the compiler for completeness with no default . Adding a new implementation
then produces compile errors everywhere a case is missing.
Q Is var dynamic typing?
No. The type is inferred once by the compiler from the initialiser and is fixed. It only saves writing the
type. It works for local variables only.
Q Why should money not be stored in a double ?
Binary floating point cannot represent most decimal fractions exactly, so sums accumulate small
errors. 0.1 + 0.2 is not exactly 0.3 . BigDecimal stores decimal digits exactly, or you can store
paise in a long .
Q What is the difference between equals and compareTo on BigDecimal?
equals is true only if value and scale both match, so 10.5 and 10.50 are not equal. compareTo
compares numeric value only and returns 0 for those two. For comparing amounts, use compareTo .
Q What is the difference between map and flatMap on a stream?
map turns each element into one result. flatMap turns each element into a stream of results and then
joins all those streams into one. For example, mapping orders to their item lists gives a stream of lists,
while flat-mapping gives one stream of items.
Q When is Optional a bad idea?
As a field or a method parameter. It adds a wrapper object and makes callers build Optionals just to
call you. It is designed as a return type that says "there may be no result".
42Beyond Core Java
Cheat sheet · Modern Java
```
var = inferred, still statically typed, locals only.
```
```
record X(a, b) = immutable data + constructor + accessors a() + equals/hashCode/toString.
```
```
Compact constructor X { ... } for validation.
```
sealed interface S permits A, B = closed set. Enables exhaustive switch with no default .
```
if (o instanceof String s) binds s . case Timeout t when t.seconds() > 30 adds a guard.
```
Text block """ for SQL and JSON.
Optional as a return type only. Prefer map / orElse / orElseThrow over isPresent + get .
```
Money: new BigDecimal("0.1") , compareTo , explicit RoundingMode .
```
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Write a record with a validating compact constructor from memory
Explain what "exhaustive switch" means and why sealed types make it possible
List the four BigDecimal traps
Rewrite an if / else if chain as a switch expression
43Beyond Core Java
C H A P T E R 6 zqzq06_concurrencyqzqz
Concurrency
Your code is correct when one person uses it. This chapter is about keeping it
correct when a thousand people use it at the same moment.
Part 2 · Java beyond the basics ⏱ 5 hours, over two or three sittings
I N T H I S C H A P T E R
Why this is the chapter that matters
🎬 P I C T U R E T H I S Tatkal at 1000 am
At exactly 1000, thousands of people press "Book" for the same train. There are 40 seats. Each
request does the same simple thing: check a seat is free, then mark it taken.
That logic is correct. A child could write it. And yet if two requests run it at the same instant, both
can see seat 23 as free, and both can mark it taken. Two families turn up for one berth.
The bug is not in any line of the code. The bug is in the timing between lines. That is what makes
concurrency hard: the code looks right, passes every test you run by hand, and fails on a busy day.
Every backend server runs many requests at once. So every backend developer needs to know three
```
things:
```
 What goes wrong when code runs in parallel
 The tools Java gives you to prevent it
 How to run work in parallel on purpose, to make things faster
```
Threads: more than one thing at a time
```
A thread is one path of execution through your program. main runs on one thread. You can start more,
and they run at the same time.
R E V I S I O N C A R D Starting threads
```
public class Hello {
```
```
public static void main(String[] args) throws InterruptedException {
```
Why this is the chapter that matters
```
Threads: more than one thing at a time
```
The race condition
Fix 1 synchronized
Fix 2 atomic classes
The invisible problem: visibility and volatile
Stop creating threads by hand: ExecutorService
Thread-safe collections
Deadlock
Virtual threads Java 21
The four ways to be thread-safe
Practice
Interview questions
44Beyond Core Java
// A Runnable is "a piece of work". A Thread is "a worker to do it".
```
Runnable work = () ->
```
```
System.out.println("Hello from " + Thread.currentThread().getName());
```
```
Thread t1 = new Thread(work, "worker-1");
```
```
Thread t2 = new Thread(work, "worker-2");
```
```
t1.start(); // start() creates a NEW thread and returns immediately.
```
```
t2.start(); // (Calling run() instead would just run it on main!)
```
```
t1.join(); // join() = "main, wait here until t1 has finished"
```
```
t2.join();
```
```
System.out.println("Both done, back on " + Thread.currentThread().getName());
```
```
}
```
```
}
```
// The first two lines may print in EITHER order. You do not control the timing.
```
⚠ WATC H O U T start() versus run()
```
```
thread.run() is an ordinary method call. It runs the work on the current thread, one after the
```
```
other, with no parallelism at all. Only thread.start() creates a new thread. Interviewers love this
```
one.
The life of a thread
STATE MEANING
```
NEW Created, start() not called yet
```
RUNNABLE Running, or ready to run when the CPU gets to it
BLOCKED Waiting to enter a synchronized block that another thread holds
```
WAITING Waiting with no time limit (for example inside join() )
```
```
TIMED_WAITING Waiting with a time limit ( sleep(1000) )
```
TERMINATED Finished
The race condition
Here is the most important experiment in this chapter. Run it yourself.
R E V I S I O N C A R D The broken counter
```
public class Race {
```
```
static int count = 0;
```
```
public static void main(String[] args) throws Exception {
```
// Each thread adds 1 to count, one lakh times.
```
Runnable work = () -> { for (int i = 0; i < 100_000; i++) count++; };
```
```
Thread a = new Thread(work);
```
```
Thread b = new Thread(work);
```
45Beyond Core Java
```
a.start(); b.start();
```
```
a.join(); b.join();
```
```
System.out.println(count); // 2 threads x 100000 = 200000 ... right?
```
```
}
```
```
}
```
🤔 PAU S E A N D P R E D I C T
Two threads each add 1 a lakh times. What gets printed?
✅ A N S W E R
A different number almost every time. Three real runs on one machine printed:
run 1: 120974
run 2: 108104
run 3: 200000
Almost 80,000 increments vanished in the first run. In the third, by luck, none did. That "sometimes it
works" is exactly why these bugs survive testing.
Why it happens
count++ looks like one step. It is really three:
 Read the current value of count
 Add one to it
 Write the result back
Two threads can interleave those steps like this:
TIME THREAD A THREAD B COUNT IN MEMORY
1 reads count  7 7
2 reads count  7 7
3 adds one  8 7
4 adds one  8 7
5 writes 8 8
6 writes 8 8
Two increments happened. The count went up by one. B's write silently destroyed A's work. This is
called a lost update, and the general situation is a race condition: the result depends on who wins the
race.
46Beyond Core Java
💡 K E Y I D E A The pattern to recognise for the rest of your career
Read, then decide or modify, then write on shared data, with nothing stopping another thread
from getting in between. You will meet this same shape again with database rows in chapter 10.
The tatkal seat, the bank balance, the stock count and this counter are all the same bug.
The lines of code where this can happen are called a critical section. The cure is always some form of:
let only one thread into the critical section at a time.
Fix 1: synchronized
🎬 P I C T U R E T H I S One key, one washroom
A small office has one washroom and one key hanging on a hook. To go in you take the key.
Anyone else who comes sees an empty hook and waits. When you come out, you hang the key
back and the next person takes it.
synchronized is that key. Java calls it a lock or monitor. Every object has one.
R E V I S I O N C A R D synchronized
```
public class SafeCounter {
```
```
private int count = 0;
```
// Only ONE thread at a time may be inside ANY synchronized method
```
// of the SAME object. Others wait (state: BLOCKED) for the key.
```
```
public synchronized void increment() {
```
```
count++; // read, add, write: now safe as a group
```
```
}
```
```
public synchronized int get() { // reads must be synchronized too!
```
```
return count;
```
```
}
```
```
}
```
// The same idea with an explicit lock object. Useful when you want to
// protect only PART of a method, or use a private lock nobody else can touch.
```
public class SafeCounter2 {
```
```
private final Object lock = new Object();
```
```
private int count = 0;
```
```
public void increment() {
```
```
synchronized (lock) { // take the key from "lock"
```
```
count++;
```
```
} // key is returned here, even if an exception is thrown
```
```
}
```
```
}
```
With synchronized , the experiment prints 200000 every single time.
47Beyond Core Java
⚠ WATC H O U T Three ways people get synchronized wrong
```
 Locking on different objects. Two threads calling increment() on two different SafeCounter
```
objects do not block each other. That is correct if they have separate counts, and a bug if they
share data through a static field.
 Synchronizing the write but not the read. A reader can then see a half-updated or stale value.
 Holding the lock while doing something slow, such as a network call. Every other thread
queues behind you for the whole duration.
Fix 2: atomic classes
For single numbers there is something lighter than a lock.
```
import java.util.concurrent.atomic.AtomicInteger;
```
```
AtomicInteger count = new AtomicInteger();
```
```
count.incrementAndGet(); // read + add + write as ONE indivisible step
```
```
count.get();
```
```
"Atomic" means cannot be split. The CPU has a special instruction (compare-and-swap) that says "set
```
this to 8 only if it is still 7, otherwise tell me and I will retry". No lock, no waiting queue. AtomicInteger ,
AtomicLong and AtomicReference use it.
The same experiment, three ways, in one real run:
plain int = 199938 <- wrong
```
synchronized = 200000
```
```
AtomicInteger = 200000
```
The invisible problem: visibility and volatile
There is a second, stranger bug. For speed, each CPU core keeps its own copy of some variables. A
thread may keep reading its old copy and never notice that another thread changed the value.
```
static boolean running = true; // shared flag
```
// Thread A
```
while (running) { /* work */ } // may loop FOREVER...
```
// Thread B, later
```
running = false; // ...because A never sees this
```
The fix is one keyword:
```
static volatile boolean running = true;
```
volatile means: always read and write this variable straight from main memory, so every thread sees
the latest value.
48Beyond Core Java
VOLATILE SYNCHRONIZED
Guarantees other threads see the latest value Yes Yes
```
Makes read-modify-write safe ( count++ ) No Yes
```
Can make threads wait No Yes
Good for Flags, a single write then many reads Any compound action
⚠ WATC H O U T volatile does not fix count++
A volatile int count still loses updates under count++ , because the three steps can still
interleave. volatile fixes visibility, not atomicity. This distinction is a classic interview question.
Stop creating threads by hand: ExecutorService
🎬 P I C T U R E T H I S Hiring a cook for every single order
Imagine a restaurant that hires a new cook when each order arrives and fires them when the dish is
done. Hiring is slow and expensive, and at lunchtime 500 cooks crash into each other in one
kitchen.
A sane restaurant has a fixed team of cooks and a queue of order slips. A free cook takes the next
slip.
```
That is a thread pool. Threads are expensive to create (each needs about 1 MB of memory), so you
```
create a few, keep them, and feed them tasks.
Your code
submits tasks ➜
Queue
waiting tasks ➜
Thread pool
4 worker threads ➜
Results
as Future s
R E V I S I O N C A R D ExecutorService and Future
```
import java.util.*;
```
```
import java.util.concurrent.*;
```
```
public class SmsBatch {
```
```
public static void main(String[] args) throws Exception {
```
// A pool of 4 reusable threads.
```
ExecutorService pool = Executors.newFixedThreadPool(4);
```
```
List<Future<String>> futures = new ArrayList<>();
```
```
for (int i = 1; i <= 4; i++) {
```
```
int n = i; // must be effectively final
```
```
// submit() hands over a task and returns IMMEDIATELY with a Future:
```
// a ticket you can exchange for the result later.
```
futures.add(pool.submit(() -> {
```
```
Thread.sleep(1000); // pretend: slow SMS provider
```
```
return "sms-" + n + " by " + Thread.currentThread().getName();
```
```
}));
```
```
}
```
49Beyond Core Java
```
for (Future<String> f : futures) {
```
```
// get() WAITS until that task is finished, then gives the result.
```
```
// If the task threw an exception, get() throws ExecutionException.
```
```
System.out.println(f.get());
```
```
}
```
// ALWAYS shut the pool down, or your program never exits.
```
pool.shutdown(); // finish queued work, take no more
```
```
pool.awaitTermination(10, TimeUnit.SECONDS); // wait for it
```
```
}
```
```
}
```
Measured on a real machine:
One after another, 4 tasks of 1 second: 4001 ms
On a pool of 4 threads: 1017 ms
sms-1 by pool-1-thread-1
sms-2 by pool-1-thread-2
sms-3 by pool-1-thread-3
sms-4 by pool-1-thread-4
Four seconds became one. Not because anything computed faster, but because the four waits
happened at the same time.
Which pool, and how big?
FACTORY METHOD WHAT YOU GET USE FOR
```
newFixedThreadPool(n) Exactly n threads,
```
unbounded queue
The default sensible choice
```
newCachedThreadPool() Creates threads as needed,
```
no limit
Dangerous under load: can create
thousands
```
newSingleThreadExecutor() One thread, tasks strictly in
```
order
Work that must not overlap
```
newScheduledThreadPool(n) Runs tasks later or repeatedly Timers, polling
```
```
newVirtualThreadPerTaskExecutor() A new virtual thread per task Lots of waiting (see below)
```
The size depends on what the tasks do:
KIND OF WORK EXAMPLE GOOD POOL SIZE
CPU-bound: busy
calculating
Resizing images,
hashing
About the number of CPU cores. More threads just
take turns.
I/O-bound: mostly waiting Database calls, HTTP
calls
Much larger. A waiting thread uses no CPU.
50Beyond Core Java
💡 K E Y I D E A The question to ask
"Is this thread working or waiting?" Calculation needs cores. Waiting needs only patience. Most
backend code is waiting: for the database, for another service, for a disk.
```
CompletableFuture: combining results
```
```
Future.get() blocks. CompletableFuture lets you say what to do when the result arrives and combine
```
several.
// Each call takes about 1 second and runs on a background thread.
```
CompletableFuture<Integer> price = CompletableFuture.supplyAsync(() -> fetchPrice());
```
```
CompletableFuture<Integer> fee = CompletableFuture.supplyAsync(() -> fetchFee());
```
```
int total = price.thenCombine(fee, Integer::sum) // when BOTH are done, add them
```
```
.get();
```
// total=290 in 1002 ms, not 2000 ms: the two calls ran side by side.
Thread-safe collections
HashMap and ArrayList are not safe when several threads change them. Two threads doing
```
map.merge("k", 1, Integer::sum) a lakh times each gave this in a real run:
```
```
HashMap = 199406 <- lost updates (it can even corrupt itself)
```
```
ConcurrentHashMap = 200000
```
INSTEAD OF USE NOTES
HashMap ConcurrentHashMap Many threads can read and write safely
```
ArrayList (read a lot, change
```
```
rarely)
```
CopyOnWriteArrayList Every write copies the whole array. Reads
never block.
```
A queue between threads LinkedBlockingQueue take() waits until something arrives
```
R E V I S I O N C A R D ConcurrentHashMap: use the atomic methods
```
Map<String, Integer> visits = new ConcurrentHashMap<>();
```
// WRONG, even on a ConcurrentHashMap: this is read-then-write in two calls.
// Another thread can slip in between get and put. Same lost update as before.
```
Integer old = visits.get("home");
```
```
visits.put("home", old == null ? 1 : old + 1);
```
// RIGHT: one call, and the map guarantees nobody gets in between.
```
visits.merge("home", 1, Integer::sum); // "add 1, or start at 1"
```
```
visits.compute("home", (key, value) -> value == null ? 1 : value + 1);
```
```
visits.computeIfAbsent("cart", key -> 0); // create only if missing
```
```
visits.putIfAbsent("faq", 0);
```
51Beyond Core Java
// A thread-safe COLLECTION does not make a SEQUENCE of calls safe.
// Each single method is atomic. Two methods in a row are not.
💡 K E Y I D E A When CopyOnWriteArrayList is the right tool
```
Think of a list of listeners or open connections: thousands of reads per second (send an update to
```
```
everyone), and a change only when someone connects or leaves. Copying the array on each rare
```
change is cheap, and readers never wait or see a half-changed list. For a list that changes
constantly it is the wrong tool.
Deadlock
🎬 P I C T U R E T H I S Two people, two doors
Two polite people meet at a narrow double door. Each holds one door open for the other and waits.
Neither walks through, because each is waiting for the other to go first. They will stand there
forever.
A deadlock is two threads each holding a lock the other needs.
```
Object a = new Object(), b = new Object();
```
```
Thread t1 = new Thread(() -> { synchronized (a) { nap(); synchronized (b) { } } });
```
```
Thread t2 = new Thread(() -> { synchronized (b) { nap(); synchronized (a) { } } });
```
// ^ opposite order!
Running this and checking after two seconds printed:
t1 state=BLOCKED t2 state=BLOCKED
Both stuck, forever, with no error message. t1 holds a and wants b . t2 holds b and wants a .
💡 K E Y I D E A How to prevent deadlock
Always take locks in the same order everywhere. If every thread locks a before b , the circle
cannot form. For a money transfer between two accounts, lock the account with the smaller id first,
whichever direction the money is going. Keep this in mind: databases deadlock in exactly the same
way, and the same rule fixes it.
Other habits that help: hold locks for as short a time as possible, never call unknown code while holding
a lock, and prefer one lock over several.
```
Virtual threads (Java 21)
```
This is the biggest change to Java concurrency in twenty years, and a fashionable interview topic.
52Beyond Core Java
The problem
```
A normal Java thread (now called a platform thread) is a thin wrapper around an operating system
```
thread. Each one costs around 1 MB of memory, and a machine can run a few thousand at most.
But a web server spends most of its time waiting: for the database, for another service. A thread that is
waiting is an expensive resource doing nothing. With 200 threads and 200 slow requests in progress,
request number 201 has to queue.
The idea
🎬 P I C T U R E T H I S The call centre
An old call centre gives each caller their own agent, who sits silent while the caller goes to find
their account number. Most agents are idle most of the time, and callers wait for a free agent.
A smarter call centre says: when your caller puts you on hold, go and help someone else. When
the first caller returns, any free agent picks them up. Ten agents now serve hundreds of callers.
```
The agents are carrier threads (real OS threads, about one per CPU core). The callers are virtual
```
```
threads: cheap objects managed by the JVM. When a virtual thread blocks on I/O, the JVM parks it
```
and gives its carrier to another virtual thread.
R E V I S I O N C A R D Virtual threads
// One virtual thread, directly:
```
Thread v = Thread.ofVirtual().start(() -> System.out.println("hi"));
```
```
v.join();
```
// The usual way: an executor that starts a NEW virtual thread per task.
// No pool size to choose. Virtual threads are cheap, so you do not reuse them.
```
try (ExecutorService executor = Executors.newVirtualThreadPerTaskExecutor()) {
```
```
for (int i = 0; i < 10_000; i++) {
```
```
executor.submit(() -> {
```
```
Thread.sleep(1000); // blocking call: the virtual thread is
```
```
return 1; // PARKED and its carrier does other work
```
```
});
```
```
}
```
```
} // close() at the end of try WAITS for every task to finish.
```
```
// (ExecutorService became AutoCloseable in Java 19.)
```
```
Measured: ten thousand tasks that each sleep for one second.
```
10,000 tasks on virtual threads: 1093 ms
10,000 tasks on a pool of 200 threads: 50053 ms
The pool of 200 needed fifty rounds of 200. The virtual threads all slept at the same time on a handful
of carriers.
In Spring Boot 3.2 and later, one line turns this on for every web request:
spring.threads.virtual.enabled: true
53Beyond Core Java
When virtual threads do not help
SITUATION WHY
CPU-heavy work There is no waiting to exploit. You still have only as many cores as you have.
A limited resource behind
them
10,000 virtual threads still share one database connection pool of 10. They just
queue there.
Code that pins the carrier See below.
Pinning
Sometimes a virtual thread cannot be parked, so it holds on to its carrier thread while it waits. That is
called pinning, and it throws away the whole benefit.
```
In Java 21 this happens when a virtual thread blocks inside a synchronized block (or inside native
```
```
code). A real measurement, 4 tasks each waiting 1 second, with the JVM limited to one carrier thread:
```
waiting inside synchronized: 4015 ms <- pinned: one at a time
waiting inside a ReentrantLock: 1001 ms <- parked properly: all together
🔬 G O I N G D E E P E R What to say in an interview
"In Java 21, blocking inside synchronized pins the virtual thread to its carrier, so for long waits it is
better to use ReentrantLock . Java 24 removed that limitation for synchronized , so on newer JDKs
it mostly stops being a concern." Knowing that this was fixed, and in which version, shows you
follow the platform and did not just memorise a blog post.
R E V I S I O N C A R D ReentrantLock: synchronized with more control
```
import java.util.concurrent.locks.ReentrantLock;
```
```
private final ReentrantLock lock = new ReentrantLock();
```
```
void update() {
```
```
lock.lock(); // take the lock (waits if someone has it)
```
```
try {
```
// critical section
```
} finally {
```
```
lock.unlock(); // ALWAYS in finally, or one exception
```
```
} // leaves the lock held forever
```
```
}
```
// Extras that synchronized does not have:
```
// lock.tryLock() -> do not wait, just tell me yes or no
```
```
// lock.tryLock(2, TimeUnit.SECONDS) -> wait, but give up after 2 seconds
```
```
// new ReentrantLock(true) -> fair: longest waiter goes first
```
The four ways to be thread-safe
When you design a class that several threads will use, pick one of these, in this order of preference:
54Beyond Core Java
STRATEGY MEANING EXAMPLE
1. Do not share Each thread gets its own data Local variables. A new object per
request.
2. Share only immutable
things
Nothing can change, so nothing can
clash
```
Records, List.of(...) , String
```
3. Use a thread-safe class Let the experts handle it AtomicInteger ,
ConcurrentHashMap
4. Lock Guard the shared, changing data synchronized , ReentrantLock
📌 R E M E M B E R
Local variables are always safe. Each thread has its own stack, so two threads running the same
method never share its locals. Trouble starts only with shared, mutable state: fields, static
variables, shared collections.
This is why a Spring @Service should have no changing fields. Spring creates one instance and every
request thread uses it at once. A field like private int counter in a service is a race condition waiting
to happen.
Practice
1 Is this class thread-safe? Why or why not?
```
class Inventory {
```
```
private final Map<String, Integer> stock = new ConcurrentHashMap<>();
```
```
void sell(String item) {
```
```
if (stock.get(item) > 0) {
```
```
stock.put(item, stock.get(item) - 1);
```
```
}
```
```
}
```
```
}
```
2 A volatile int hits is incremented with hits++ from 10 threads. Will the final count be correct?
3 You have 8 CPU cores. Task A resizes images. Task B calls a slow external API. Roughly how big
should each pool be?
4 What does this print, and how many threads are created?
```
Thread t = new Thread(() -> System.out.println(Thread.currentThread().getName()));
```
```
t.run();
```
```
5 Two methods transfer money: transfer(a, b) locks a then b . A request from Asha to Ravi and
```
one from Ravi to Asha arrive together. What can happen, and how do you fix it?
6 You switch your service to virtual threads and the database starts rejecting connections. Why?
55Beyond Core Java
Interview questions
Q What is a race condition?
A bug where the result depends on the timing of threads. The usual form is read-modify-write on
shared data: two threads read the same value, both compute a new one, and one write overwrites the
other, so an update is lost.
Q What is the difference between synchronized and volatile ?
volatile only guarantees that reads see the latest write. It does not make a compound action like
count++ atomic. synchronized gives mutual exclusion, so a group of operations runs as a unit, and it
also guarantees visibility. Use volatile for simple flags and synchronized or atomics for read-
modify-write.
Q Why use a thread pool and not create a thread per task?
Creating a platform thread is expensive in time and memory, and an unlimited number of threads can
exhaust the machine. A pool reuses a fixed number of threads, queues extra work, and gives you one
place to control how much runs at once.
Q What is the difference between Runnable and Callable ?
```
Runnable.run() returns nothing and cannot throw checked exceptions. Callable.call() returns a
```
value and can throw. Submitting a Callable gives a Future holding the result.
Q What is a deadlock and how do you avoid it?
Two or more threads each waiting for a lock that another holds, so none can continue. Avoid it by
acquiring locks in a consistent global order, holding them briefly, using tryLock with a timeout, and
reducing how many locks are needed at once.
Q How does ConcurrentHashMap differ from a synchronized HashMap?
A synchronized map uses one lock for everything, so only one thread can use it at a time.
ConcurrentHashMap locks only the small part being changed, and reads do not block, so many threads
work on it at once. It also offers atomic compound methods such as merge , compute and
putIfAbsent .
Q What are virtual threads and when would you use them?
Lightweight threads managed by the JVM and not tied one-to-one to OS threads. When one blocks
on I/O, the JVM parks it and reuses its carrier thread for other work. They suit workloads with many
tasks that mostly wait, such as HTTP or database calls, and let you write simple blocking code that
still scales. They do not speed up CPU-bound work.
Q What is thread pinning?
When a virtual thread cannot be unmounted from its carrier while blocked, so the carrier is stuck too.
In Java 21 this happens when blocking inside a synchronized block or native code. ReentrantLock
avoids it, and Java 24 removed the synchronized case.
Q Is i++ atomic? What about on a volatile field?
No in both cases. It is a read, an add and a write. volatile does not change that.
```
AtomicInteger.incrementAndGet() is atomic.
```
56Beyond Core Java
Q Why should a Spring service not keep request data in fields?
Services are singletons by default: one object shared by all request threads. A mutable field is shared
mutable state, so concurrent requests would overwrite each other's data. Keep request data in local
variables or method parameters.
Cheat sheet · Concurrency
Race condition = read, modify, write on shared data with a gap in between.
```
synchronized = one thread at a time per lock. Also gives visibility.
```
```
volatile = visibility only. Does not fix count++ .
```
```
AtomicInteger = lock-free atomic counter.
```
```
Never new Thread per task. Use ExecutorService . Always shutdown() .
```
CPU-bound → pool ≈ cores. I/O-bound → large pool or virtual threads.
```
ConcurrentHashMap : use merge / compute / putIfAbsent . Two calls in a row are not atomic.
```
Deadlock → always lock in the same order.
Virtual threads: cheap, great for waiting, useless for CPU work, pinned by synchronized in Java 21.
Safest code: no shared mutable state. Locals and immutables are always safe.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Draw the lost-update timeline for count++ from memory
Explain why volatile is not enough for a counter
Write an ExecutorService example with submit , get and shutdown
Explain virtual threads using the call-centre picture
Say what pinning is and which Java version changed it
57Beyond Core Java
C H A P T E R 7 zqzq07_sqlqzqz
SQL that actually gets used
Java is where your logic lives. SQL is where your data lives. A backend
developer who is weak at SQL is a driver who cannot reverse.
Part 3 · Databases, properly ⏱ 4 hours
I N T H I S C H A P T E R
Why SQL deserves real effort
Many Java learners treat the database as a box that Hibernate talks to. That works until the first slow
page, the first wrong report, or the first interview question that starts with "write a query that...".
Here is the honest situation: in most real backend bugs and most real performance problems, the
database is where the action is. Your Java code is usually a thin layer that asks the database a
question. If the question is wrong or slow, no amount of clean Java fixes it.
Every result shown in this part of the book was produced on a real PostgreSQL 16 server. Start your
own with the Docker command from chapter 4 and run everything as you go.
Why SQL deserves real effort
Tables, keys and constraints
How a query is really executed
Joins
NULL the value that is not a value
```
Grouping: questions about many rows at once
```
Subqueries, EXISTS and a trap
```
CTEs: naming the steps
```
Window functions
Writing data: insert, update, delete
A taste of JSONB
Practice
Interview questions
58Beyond Core Java
✍ YO U R T U R N Set up the TiffinBox tables
```
Open a SQL shell ( docker exec -it tiffin-db psql -U postgres -d tiffinbox ) and paste this. You
```
will use these tables for four chapters.
```
create table customers (
```
id bigserial primary key,
name text not null,
phone text not null unique,
city text not null
```
);
```
```
create table orders (
```
id bigserial primary key,
```
customer_id bigint not null references customers(id),
```
status text not null,
```
amount numeric(10,2) not null,
```
```
created_at timestamptz not null default now()
```
```
);
```
```
insert into customers (name, phone, city) values
```
```
('Asha','9000000001','Indore'), ('Ravi','9000000002','Bhopal'),
```
```
('Meera','9000000003','Indore'), ('Kabir','9000000004','Pune'),
```
```
('Zoya','9000000005','Indore');
```
```
insert into orders (customer_id, status, amount, created_at) values
```
```
(1, 'DELIVERED', 250, '2026-11-01 12:10+05:30'),
```
```
(1, 'DELIVERED', 400, '2026-11-03 13:00+05:30'),
```
```
(1, 'CANCELLED', 180, '2026-11-05 12:30+05:30'),
```
```
(2, 'DELIVERED', 900, '2026-11-02 12:45+05:30'),
```
```
(2, 'PLACED', 320, '2026-11-06 12:05+05:30'),
```
```
(3, 'DELIVERED', 120, '2026-11-04 13:20+05:30'),
```
```
(4, 'DELIVERED', 560, '2026-11-04 12:15+05:30'),
```
```
(4, 'DELIVERED', 240, '2026-11-06 13:40+05:30');
```
```
Notice: Zoya has no orders. That is on purpose. She will expose several bugs later.
```
Tables, keys and constraints
A table is a list of rows with fixed columns. The interesting part is the rules you attach, called
constraints.
CONSTRAINT WHAT IT PROMISES EXAMPLE ABOVE
primary key Each row has a unique, non-null identity id
not null This column always has a value name
unique No two rows share this value phone
```
references (foreign key) The value must exist in another table orders.customer_id
```
```
check (...) A condition that must hold check (amount > 0)
```
59Beyond Core Java
💡 K E Y I D E A Constraints are your last line of defence
Your Java code checks rules too. But code has bugs, two requests race, and someone runs a
script by hand at 2 am. A constraint is checked by the database every time, for everyone, even
under a race. If a rule must never be broken, put it in the database as well as in the code.
Types worth knowing
TYPE USE IT FOR WHY
bigint /
bigserial
IDs int runs out at about 2.1 billion
```
text Strings In PostgreSQL there is no speed benefit to varchar(n)
```
```
numeric(10,2) Money Exact decimals. Maps to BigDecimal . Never float or
```
double .
timestamptz Moments in time Stores an exact instant. Plain timestamp has no time zone
and causes bugs.
boolean Yes/no
uuid IDs you can generate
anywhere
No central counter needed
jsonb Flexible JSON data Stored parsed, can be indexed and compared
How a query is really executed
You write a query in one order. The database runs it in another. Knowing the real order explains half of
all SQL error messages.
FROM 
JOIN
pick the
tables
➜ WHEREfilter rows ➜
GROUP
BY
make
groups
➜
HAVING
filter
groups
➜
SELECT
choose
columns
➜
ORDER
BY
sort
➜ LIMITcut
🤔 PAU S E A N D P R E D I C T
Why does this fail?
```
select amount * 2 as doubled from orders where doubled > 500;
```
✅ A N S W E R
WHERE runs before SELECT . When the filter is evaluated, the name doubled does not exist yet. Write
where amount * 2 > 500 . The alias is available in ORDER BY , because sorting happens after SELECT .
60Beyond Core Java
Joins
A join answers a question that needs two tables. "Show orders with the customer's name."
Inner join: only the matches
select c.name, o.id as order_id, o.amount
from customers c
join orders o on o.customer_id = c.id -- the rule for matching rows
where c.city = 'Indore'
```
order by c.name, o.id;
```
name | order_id | amount
-------+----------+--------
Asha | 1 | 250.00
Asha | 2 | 400.00
Asha | 3 | 180.00
Meera | 6 | 120.00
Zoya lives in Indore but does not appear. An inner join keeps a row only when both sides match. No
orders, no row.
Left join: keep everyone on the left
```
select c.name, count(o.id) as orders, coalesce(sum(o.amount), 0) as spent
```
from customers c
left join orders o on o.customer_id = c.id
group by c.name
```
order by c.name;
```
name | orders | spent
-------+--------+---------
Asha | 3 | 830.00
Kabir | 2 | 800.00
Meera | 1 | 120.00
Ravi | 2 | 1220.00
Zoya | 0 | 0
Now Zoya is there. A left join keeps every row from the left table. Where there is no match, the right-
side columns are filled with NULL .
```
⚠ WATC H O U T count(*) versus count(column)
```
```
In that query, count(*) would give Zoya 1, because the left join produced one row for her (with
```
```
nulls). count(o.id) counts only rows where o.id is not null, so it correctly gives 0. This exact
```
mistake appears in real dashboards.
JOIN KEEPS
```
join (inner) Only rows with a match on both sides
```
left join All left rows, matched or not
61Beyond Core Java
JOIN KEEPS
```
right join All right rows (rare: just swap the tables and use left)
```
full join Everything from both sides
```
NULL: the value that is not a value
```
NULL means "unknown". Any comparison with unknown is itself unknown.
```
select (null = null) as eq, (null is null) as is_null;
```
eq | is_null
----+---------
| t
```
null = null is not true and not false. It is NULL . And WHERE keeps a row only when the condition is
```
true.
📌 R E M E M B E R
```
Never write = NULL . Always IS NULL or IS NOT NULL . Use coalesce(x, 0) to replace a null with a
```
default.
```
Grouping: questions about many rows at once
```
"How much revenue did each city bring in from delivered orders, for cities above 500?"
```
select c.city, count(*) as delivered, sum(o.amount) as revenue
```
from orders o
join customers c on c.id = o.customer_id
where o.status = 'DELIVERED' -- filters ROWS, before grouping
group by c.city
```
having sum(o.amount) > 500 -- filters GROUPS, after grouping
```
```
order by revenue desc;
```
city | delivered | revenue
--------+-----------+---------
Bhopal | 1 | 900.00
Pune | 2 | 800.00
Indore | 3 | 770.00
💡 K E Y I D E A WHERE versus HAVING
WHERE decides which rows go into the groups. HAVING decides which groups come out. A
```
condition on sum(...) or count(...) can only go in HAVING , because those values do not exist
```
until grouping is done.
62Beyond Core Java
The rule that causes the famous error: every column in SELECT must either be in GROUP BY or be inside
an aggregate like sum , count , max . Otherwise the database would not know which of the group's rows
to show.
Subqueries, EXISTS and a trap
"Which customers have never ordered?"
select c.name
from customers c
```
where not exists (
```
-- "is there any order for this customer?"
select 1 from orders o where o.customer_id = c.id
```
);
```
-- Zoya
EXISTS stops at the first match and only cares whether a row exists, so it is fast and safe.
⚠ WATC H O U T The NOT IN trap
This looks equivalent:
```
select name from customers where id not in (select customer_id from orders);
```
It works here. But if the subquery ever returns one NULL, the whole query returns zero rows.
Tested on the real data with a single null added to the list: result count 0 .
```
Why: x NOT IN (1, 2, NULL) means x <> 1 AND x <> 2 AND x <> NULL . The last part is unknown,
```
so the whole thing is never true. Use NOT EXISTS .
```
CTEs: naming the steps
```
```
A common table expression ( WITH ) lets you name a sub-result and build on it, like a local variable.
```
"Customers who spent more than the average customer."
```
with spend as ( -- step 1: total per customer
```
```
select customer_id, sum(amount) as total
```
from orders
where status = 'DELIVERED'
group by customer_id
```
)
```
select c.name, s.total -- step 2: compare to the average of step 1
from spend s
join customers c on c.id = s.customer_id
```
where s.total > (select avg(total) from spend)
```
```
order by s.total desc;
```
63Beyond Core Java
name | total
-------+--------
Ravi | 900.00
Kabir | 800.00
Asha | 650.00
Window functions
This is the feature that separates people who "know SQL" from people who can solve problems with it.
🎬 P I C T U R E T H I S The class rank list
A teacher has marks for every student in every section. She wants each student's rank within their
own section, written next to their name.
GROUP BY section would squash each section into one row and lose the students. She does not
want to collapse the rows. She wants to look across related rows while keeping every row.
That is a window function: a calculation over a "window" of rows related to the current row,
without merging them.
R E V I S I O N C A R D Window functions
select o.id,
c.name,
o.amount,
-- Running total per customer, in time order.
```
-- PARTITION BY = "restart for each customer" (like GROUP BY, but rows stay)
```
-- ORDER BY = "in this order inside the partition"
```
sum(o.amount) over (partition by o.customer_id order by o.created_at) as running,
```
```
-- Rank across ALL orders by amount (no PARTITION BY = one big window)
```
```
rank() over (order by o.amount desc) as rnk
```
from orders o
join customers c on c.id = o.customer_id
```
order by c.name, o.created_at;
```
id | name | amount | running | rnk
----+-------+--------+---------+-----
1 | Asha | 250.00 | 250.00 | 5
2 | Asha | 400.00 | 650.00 | 3
3 | Asha | 180.00 | 830.00 | 7
7 | Kabir | 560.00 | 560.00 | 2
8 | Kabir | 240.00 | 800.00 | 6
6 | Meera | 120.00 | 120.00 | 8
4 | Ravi | 900.00 | 900.00 | 1
5 | Ravi | 320.00 | 1220.00 | 4
All eight rows are still there, each with extra knowledge about its neighbours.
64Beyond Core Java
FUNCTION GIVES
```
row_number() 1, 2, 3, 4 with no ties
```
```
rank() 1, 2, 2, 4 (ties share a rank, then a gap)
```
```
dense_rank() 1, 2, 2, 3 (ties share, no gap)
```
```
sum() / avg() / count() over (...) Running or per-partition totals
```
```
lag(x) / lead(x) The value from the previous / next row
```
The pattern you will be asked: "top N per group"
"Show each customer's most recent order."
select name, order_id, amount
```
from (
```
select c.name, o.id as order_id, o.amount,
```
row_number() over (partition by o.customer_id
```
```
order by o.created_at desc) as rn
```
from orders o
join customers c on c.id = o.customer_id
```
) t
```
```
where rn = 1; -- keep only number 1 in each customer's window
```
name | order_id | amount
-------+----------+--------
Asha | 3 | 180.00
Kabir | 8 | 240.00
Meera | 6 | 120.00
Ravi | 5 | 320.00
💡 K E Y I D E A Why the subquery is needed
Window functions run at the SELECT stage, which is after WHERE . So you cannot write where
```
row_number() over (...) = 1 . Compute the number in an inner query, then filter in the outer one.
```
Change rn = 1 to rn <= 3 for "top 3 per customer". This pattern is also how fair work queues
give each customer a turn.
Writing data: insert, update, delete
```
insert into orders (customer_id, status, amount) values (5, 'PLACED', 300)
```
```
returning id; -- hand back the generated id in the same trip
```
```
update orders set status = 'DELIVERED' where id = 9;
```
```
delete from orders where id = 9;
```
65Beyond Core Java
⚠ WATC H O U T The WHERE you forgot
```
update orders set status = 'CANCELLED'; with no WHERE cancels every order in the table. Before
```
running an UPDATE or DELETE by hand, run it as a SELECT with the same WHERE and look at what it
would touch.
```
Upsert: insert, or do something else if it exists
```
Often you want "insert this row, but if it is already there, do not fail". PostgreSQL has ON CONFLICT .
```
R E V I S I O N C A R D ON CONFLICT (upsert)
```
-- A payment carries a key chosen by the client. It is UNIQUE in the table.
```
create table payments (
```
id bigserial primary key,
```
order_id bigint not null references orders(id),
```
```
amount numeric(10,2) not null,
```
status text not null,
idempotency_key text not null unique
```
);
```
-- DO NOTHING: "insert it, unless that key already exists".
```
insert into payments (order_id, amount, status, idempotency_key)
```
```
values (5, 320, 'SUCCESS', 'pay-abc-123')
```
```
on conflict (idempotency_key) do nothing
```
```
returning id;
```
-- first time: returns id = 1
-- second time: returns NO ROWS, and inserts nothing. No error.
-- DO UPDATE: "insert it, or merge with the existing row".
```
create table daily_sales (day date primary key, total numeric not null);
```
```
insert into daily_sales values ('2026-11-06', 320)
```
```
on conflict (day) do update
```
set total = daily_sales.total + excluded.total -- excluded = the row you TRIED to insert
```
returning *;
```
-- first run: 2026-11-06 | 320
```
-- second run (with 240): 2026-11-06 | 560
```
💡 K E Y I D E A Why not "select first, then insert if missing"?
Because two requests can both run the select , both see nothing, and both insert. That is the
check-then-act race from the concurrency chapter, now in the database. ON CONFLICT makes the
unique index decide, in one atomic step. Remember this when we reach idempotency in chapter
10.
insert ... select
You can insert the result of a query, with no Java loop in between. The database moves the rows itself,
which is far faster than fetching them into your application and sending them back.
```
insert into archived_orders (id, customer_id, amount)
```
```
select id, customer_id, amount from orders where created_at < '2026-01-01';
```
66Beyond Core Java
A taste of JSONB
```
select '{"a":1,"b":2}'::jsonb = '{"b":2, "a":1.0}'::jsonb as same_as_jsonb,
```
```
'{"a":1,"b":2}'::text = '{"b":2,"a":1}'::text as same_as_text;
```
same_as_jsonb | same_as_text
---------------+--------------
t | f
jsonb stores JSON in parsed form, so key order, spaces and 1 versus 1.0 do not matter when
comparing. As text they are different strings. This is handy when you need to ask "is this the same
request body as before?"
Practice
1 Write a query for: each city, and the number of customers in it who have placed at least one order.
```
2 What is wrong with select city, name, count(*) from customers group by city; ?
```
```
3 Write a query returning each customer's largest order (name, order id, amount).
```
```
4 select count(*) from orders where status <> 'CANCELLED'; Would a row with status NULL be
```
counted?
5 You need to record a page view count per day: insert a row for today with 1, or add 1 if today's row
exists. One statement.
Interview questions
Q What is the difference between WHERE and HAVING?
WHERE filters individual rows before grouping. HAVING filters groups after aggregation, so it is the only
place a condition on sum or count can go.
Q Explain inner join and left join.
An inner join returns rows only where both tables have a match. A left join returns every row of the
left table, and fills the right table's columns with NULL where there is no match.
Q What is the difference between rank, dense_rank and row_number?
row_number gives a unique sequence 1, 2, 3, 4 even for ties. rank gives ties the same number and
then skips: 1, 2, 2, 4. dense_rank gives ties the same number without skipping: 1, 2, 2, 3.
Q How would you get the top 3 orders per customer?
```
Number the rows with row_number() over (partition by customer_id order by amount desc) in a
```
subquery, then filter where rn <= 3 in the outer query, because window functions cannot be used
directly in WHERE .
Q Why is NOT IN dangerous with a subquery?
If the subquery returns any NULL, the comparison becomes unknown for every row and the query
returns nothing. NOT EXISTS does not have this problem.
67Beyond Core Java
Q What is an upsert and how do you do it in PostgreSQL?
Insert a row, or update the existing one if it conflicts with a unique constraint. In PostgreSQL INSERT
```
... ON CONFLICT (column) DO UPDATE SET ... or DO NOTHING . It is atomic, unlike a separate select
```
followed by an insert.
Q Why does NULL = NULL not return true?
NULL means unknown, and comparing two unknowns gives unknown. SQL uses three-valued logic:
true, false and unknown. Use IS NULL to test for it.
Q What is the difference between DELETE, TRUNCATE and DROP?
DELETE removes chosen rows and can be filtered and rolled back. TRUNCATE removes all rows very
quickly without scanning them. DROP removes the table itself, structure included.
Cheat sheet · SQL
Execution order: FROM  WHERE  GROUP BY  HAVING  SELECT  ORDER BY  LIMIT
Inner join = matches only. Left join = all left rows, NULLs where no match.
```
count(*) counts rows. count(col) skips NULLs.
```
IS NULL , never = NULL . Prefer NOT EXISTS over NOT IN .
WHERE filters rows. HAVING filters groups.
```
Window: f() over (partition by ... order by ...) . Rows are kept.
```
```
Top N per group: row_number() in a subquery, filter outside.
```
```
Upsert: insert ... on conflict (col) do nothing | do update set ...
```
returning gives back generated values in the same statement.
```
Money: numeric . Time: timestamptz . IDs: bigint .
```
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Write an inner join and a left join and predict the row counts before running
Explain the NOT IN trap to someone
Write "latest order per customer" with a window function from memory
Write an upsert from memory
Say the query execution order aloud
68Beyond Core Java
C H A P T E R 8 zqzq08_indexesqzqz
Indexes and EXPLAIN
The difference between a query that takes 37 milliseconds and one that takes
0.1 is usually one line of SQL that you write once.
Part 3 · Databases, properly ⏱ 3 hours
I N T H I S C H A P T E R
What an index is
🎬 P I C T U R E T H I S The book with no index
You have a 600-page Java textbook and want every page that mentions "HashMap". With no index
at the back, you turn all 600 pages. That is a sequential scan.
With an index, you look up "HashMap" in an alphabetical list, read "pages 212, 340, 341", and go
straight there. Three page turns, not 600.
A database index is the same thing: a separate, sorted structure that says "rows with this value
live here". And like a book's index, it costs paper and must be updated whenever the book
changes.
PostgreSQL's default index is a B-tree: a sorted tree that stays shallow even for huge tables. Finding
one value among a million rows takes about 3 or 4 steps, not a million.
Root
"AM go left, NZ go
right"
➜ Branchnarrower ranges ➜
Leaf
sorted values + row
locations
➜ Table row
Each level cuts the search space hugely. A million rows is only about three levels deep.
Because a B-tree is sorted, it helps with more than equality:
AN INDEX ON AMOUNT CAN SERVE EXAMPLE
Equality where amount = 500
Ranges where amount between 100 and 200
```
Sorting order by amount (it is already in order)
```
What an index is
See it for yourself
Composite indexes and the phone book rule
When an index is not used
Partial indexes: index only what you query
Index-only scans
Indexes are not free
Statistics, ANALYZE and stale plans
A checklist for choosing indexes
Practice
Interview questions
69Beyond Core Java
AN INDEX ON AMOUNT CAN SERVE EXAMPLE
```
Min and max select max(amount)
```
Prefix matches where name like 'Ash%'
See it for yourself
The numbers below are from a real table of one million orders 73 MB on PostgreSQL 16.
✍ YO U R T U R N Build the big table
```
create table big_orders (
```
id bigserial primary key, customer_id bigint not null, status text not null,
```
amount numeric(10,2) not null, city text not null, created_at timestamptz not null);
```
```
insert into big_orders (customer_id, status, amount, city, created_at)
```
```
select (random()*50000)::int + 1,
```
case when g % 100 < 2 then 'PENDING'
when g % 100 < 5 then 'CANCELLED' else 'DELIVERED' end,
```
(50 + random()*950)::numeric(10,2),
```
```
(array['Indore','Bhopal','Pune','Mumbai','Delhi'])[1 + (g % 5)],
```
```
timestamptz '2026-01-01' + (g || ' seconds')::interval * 26
```
```
from generate_series(1, 1000000) g;
```
```
analyze big_orders;
```
EXPLAIN asking the database for its plan
Put EXPLAIN ANALYZE in front of any query. The database runs it and tells you how it did it and how long
each step took.
The plans in this chapter are trimmed to the lines that matter. Your real output will also show cost
estimates and timings on every line.
Without an index:
```
explain analyze select * from big_orders where customer_id = 4242;
```
```
Seq Scan on big_orders (actual rows=19 loops=1)
```
```
Filter: (customer_id = 4242)
```
Rows Removed by Filter: 999981
Execution Time: 37.324 ms
Read it like a sentence: "I scanned the whole table in order, checked the filter on every row, threw away
999,981 rows, and kept 19."
Now add an index and run the same query:
```
create index idx_big_customer on big_orders (customer_id);
```
70Beyond Core Java
```
Bitmap Heap Scan on big_orders (actual rows=19 loops=1)
```
```
Recheck Cond: (customer_id = 4242)
```
Heap Blocks: exact=19
```
-> Bitmap Index Scan on idx_big_customer (actual rows=19 loops=1)
```
```
Index Cond: (customer_id = 4242)
```
Execution Time: 0.145 ms
"I asked the index for customer 4242, it gave me 19 locations, and I fetched just those."
💡 K E Y I D E A 37 ms to 0.145 ms
That is about 250 times faster, from one create index . And the gap grows with the table. At 100
million rows the scan takes seconds and the index lookup is still well under a millisecond.
Words you will see in plans
PLAN NODE PLAIN MEANING GOOD OR BAD?
Seq Scan Read the whole table Bad on big tables when you want few rows.
Fine for small tables or when you want most
rows.
Index Scan Walk the index, fetch matching rows Good
Bitmap Index Scan +
Bitmap Heap Scan
Collect many locations from the
index first, then fetch them in table
order
Good for "some" rows
Index Only Scan Answered from the index alone,
table not touched
Best
Rows Removed by
Filter
Rows that were read and then
discarded
A big number here means wasted work
Sort An explicit sort was needed Sometimes avoidable with the right index
📌 R E M E M B E R
EXPLAIN shows the plan. EXPLAIN ANALYZE actually runs the query and shows real times. Be
careful with EXPLAIN ANALYZE on an UPDATE or DELETE : it really changes the data.
Composite indexes and the phone book rule
An index can cover several columns. The order of the columns matters enormously.
71Beyond Core Java
🎬 P I C T U R E T H I S The phone directory
A paper phone directory is sorted by surname, then first name.
Find "Verma, Yash"? Easy.
Find everyone called "Verma"? Easy, they are all together.
Find everyone whose first name is "Yash"? Useless. They are scattered through the whole
book.
```
A composite index on (surname, first_name) behaves exactly like this. It helps queries that use
```
```
the leftmost column(s), and not ones that skip them.
```
```
create index idx_big_cust_created on big_orders (customer_id, created_at desc);
```
"This customer's five most recent orders":
explain analyze
```
select * from big_orders where customer_id = 4242 order by created_at desc limit 5;
```
```
Limit (actual rows=5 loops=1)
```
```
-> Index Scan using idx_big_cust_created on big_orders (actual rows=5 loops=1)
```
```
Index Cond: (customer_id = 4242)
```
Execution Time: 0.054 ms
Notice there is no Sort step. Inside the index, one customer's rows are already stored newest-first, so
the database reads the first five and stops.
Now a query on the second column only:
explain analyze
```
select count(*) from big_orders
```
```
where created_at >= '2026-06-01' and created_at < '2026-06-02';
```
```
Aggregate (actual rows=1 loops=1)
```
```
-> Seq Scan on big_orders (actual rows=3323 loops=1)
```
Rows Removed by Filter: 996677
Execution Time: 52.933 ms
Back to a full scan. The index starts with customer_id , and this query does not mention it. First name
without the surname.
💡 K E Y I D E A How to order columns in a composite index
 Columns compared with = come first.
 Then the column you sort or range-filter by.
```
For where customer_id = ? order by created_at desc , that gives (customer_id, created_at
```
```
desc) .
```
72Beyond Core Java
When an index is not used
Having an index does not mean the database will use it. These four cases cause most "but I added an
index!" confusion.
1. The query wants most of the table
```
explain select * from big_orders where status = 'DELIVERED'; -- 95% of rows
```
Seq Scan on big_orders
```
Filter: (status = 'DELIVERED'::text)
```
Even with an index on status , PostgreSQL chose a full scan. It is right. Jumping around an index to
fetch 950,000 rows one at a time is slower than reading the table straight through. An index helps when
it is selective: when it narrows things down to a small fraction.
2. A function wraps the column
```
explain select count(*) from big_orders where lower(city) = 'pune';
```
Aggregate
-> Seq Scan on big_orders
```
Filter: (lower(city) = 'pune'::text)
```
```
The index stores city values, not lower(city) values. The fix is either to compare the plain column
```
```
( where city = 'Pune' used the index in the same test), or to index the expression: create index on
```
```
big_orders (lower(city)) .
```
3. A leading wildcard
where name like 'Ash%' can use an index: all names starting with "Ash" sit together. where name like
'%sha' cannot: there is no way to jump to "names ending in sha" in a list sorted from the first letter.
4. Stale statistics
This one deserves its own section below.
Partial indexes: index only what you query
In the big table, only 2% of orders are PENDING . Suppose a worker repeatedly asks: "give me the 10
oldest pending orders".
With a plain index on status :
```
Limit (actual rows=10 loops=1)
```
```
-> Sort (actual rows=10 loops=1)
```
Sort Key: created_at
```
-> Index Scan using idx_big_status on big_orders (actual rows=20000 loops=1)
```
Execution Time: 7.152 ms
73Beyond Core Java
It fetched all 20,000 pending rows and sorted them to return 10.
Now a partial index: an index with a WHERE clause, containing only the rows you care about, sorted the
way you need them.
```
create index idx_big_pending on big_orders (created_at) where status = 'PENDING';
```
```
Limit (actual rows=10 loops=1)
```
```
-> Index Scan using idx_big_pending on big_orders (actual rows=10 loops=1)
```
Execution Time: 0.055 ms
It read exactly 10 entries and stopped. 130 times faster. And look at the size:
partial index: 456 kB
full index: 30 MB
💡 K E Y I D E A Where partial indexes shine
Any table where a small "active" slice is queried constantly and the rest is history: pending jobs,
unpaid invoices, open tickets, tokens that are still waiting. The index stays tiny and fast however
large the history grows.
Unique partial indexes: business rules in the database
Combine unique with a WHERE and you can express rules like "a customer may have at most one order
in status PLACED at a time".
create unique index uq_one_placed_per_customer
```
on big_orders (customer_id) where status = 'PLACED';
```
```
insert ... (customer 7, 'PLACED') -- ok
```
```
insert ... (customer 7, 'PLACED') -- ERROR: duplicate key value violates unique
```
-- constraint "uq_one_placed_per_customer"
```
insert ... (customer 7, 'DELIVERED') -- ok: the rule only covers PLACED rows
```
The same idea gives you "one active token per person", "one open cart per user", "a staff member can
serve one customer at a time". Even if two requests race past your Java check, the database refuses
the second one.
Index-only scans
If the index already contains every column the query needs, the database never visits the table.
```
explain analyze select customer_id, created_at from big_orders where customer_id = 4242;
```
```
Index Only Scan using idx_big_cust_created on big_orders (actual rows=19 loops=1)
```
Heap Fetches: 0
Execution Time: 0.044 ms
74Beyond Core Java
Heap Fetches: 0 means the table was not touched at all. To add extra columns to an index just for this
```
purpose, PostgreSQL has create index ... on t (a) include (b, c) .
```
Indexes are not free
COST WHY
Slower writes Every INSERT , and every UPDATE of an indexed column, must update each index too
Disk space The composite index above is 30 MB on a 73 MB table
Maintenance More to keep in memory, vacuum and back up
So do not index every column "just in case". Index for the queries you actually run.
💡 K E Y I D E A What is indexed automatically
A primary key and every unique constraint create an index for you. Foreign key columns do not.
A column like orders.customer_id is not indexed unless you ask, and it is nearly always worth it,
because "all orders of this customer" is such a common query.
Statistics, ANALYZE and stale plans
Here is something that surprises even experienced developers.
The database does not look at your data when it plans a query. That would be too slow. It looks at
```
statistics: a summary of each table (how many rows, how values are spread) collected by a command
```
called ANALYZE . A background process, autovacuum, runs it now and then.
If the statistics are out of date, the planner makes decisions for a table that no longer exists.
A real demonstration. A table had 100 rows when it was last analyzed. Then 300,000 rows were loaded.
```
explain select * from st where ref like 'X1%';
```
```
Before ANALYZE: Seq Scan on st (cost=0.00..3651.75 rows=16 ...)
```
```
After ANALYZE: Seq Scan on st (cost=0.00..5374.25 rows=112159 ...)
```
Before, the planner believed the query would return 16 rows. The truth was about 112,000. A planner
that is wrong by a factor of 7,000 chooses the wrong join methods, the wrong indexes and the wrong
order.
⚠ WATC H O U T The bug this causes in real life
A batch job loads a large file into a table and immediately runs heavy queries on it. Autovacuum
has not caught up yet, so the queries are planned as if the table were nearly empty, and they
crawl. A while later the same job is mysteriously fast. The fix is one line after the bulk load: ANALYZE
```
table_name;
```
If you ever see "the first run after a big import is slow, later runs are fine", think of statistics first.
75Beyond Core Java
A checklist for choosing indexes
 Find the query that is slow. Run EXPLAIN ANALYZE .
 Look for Seq Scan with a large Rows Removed by Filter .
 Index the columns in WHERE that use = , then the ORDER BY or range column.
 If only a small slice of rows is ever queried, make it a partial index.
 Run EXPLAIN ANALYZE again. Measure. Do not assume.
 Check you did not just slow down a write-heavy table for a query that runs once a day.
Practice
```
1 A table has an index on (city, created_at) . Which of these can use it well? (a) where city =
```
```
'Pune' (b) where created_at > '2026-06-01' (c) where city = 'Pune' and created_at > '2026-06-
```
```
01' (d) where city = 'Pune' order by created_at
```
```
2 You add an index on orders(status) . 97% of orders are DELIVERED . Will where status =
```
'DELIVERED' use it? Will where status = 'PENDING' ?
```
3 A query where lower(email) = ? is slow although email is indexed. Why, and what are two fixes?
```
4 After loading 5 lakh rows into an empty table, the very next query is slow, and the plan shows
```
rows=1 where thousands came back. What do you do?
```
5 Why does adding five indexes to a table make inserts slower?
Interview questions
Q What is an index and how does it speed up queries?
A separate sorted data structure, usually a B-tree, mapping column values to row locations. The
database can find matching rows in a few steps without reading the whole table. The cost is extra
storage and slower writes.
Q What is a composite index and why does column order matter?
An index on more than one column, sorted by the first column, then the second, and so on. It can be
used by queries that filter on a leftmost prefix of its columns. A query that skips the first column
cannot use it efficiently.
Q When would the database ignore an index?
When the filter matches a large share of the table, when the column is wrapped in a function or cast,
with a leading wildcard in LIKE , when the table is tiny, or when statistics are stale and the planner
misjudges the row count.
Q What is a partial index?
An index with a WHERE clause that covers only some rows, for example only pending jobs. It is smaller
and faster than a full index and ideal when queries always target a small active subset. Combined
with UNIQUE it can enforce rules such as "one active record per user".
76Beyond Core Java
Q What is a covering index or index-only scan?
When the index contains every column the query needs, the database answers from the index
without reading the table. In PostgreSQL you can add non-key columns with INCLUDE .
Q How do you investigate a slow query?
Run EXPLAIN ANALYZE and read the plan: look for sequential scans on large tables, large "rows
removed by filter", sorts, and estimates that differ wildly from actual row counts. Then add or adjust
an index, or refresh statistics with ANALYZE , and measure again.
Q What is the difference between a clustered and a non-clustered index?
In a clustered index the table rows themselves are stored in index order, so there can be only one per
table. MySQL's InnoDB stores every table that way by primary key. PostgreSQL tables are heaps, and
all its indexes are separate structures pointing into the table.
Q Does a foreign key create an index?
The referenced side, a primary key or unique column, is always indexed. The referencing column is
not indexed automatically in PostgreSQL, so you usually add one yourself.
Cheat sheet · Indexes
```
Index = sorted lookup structure. Faster reads, slower writes, more space.
```
EXPLAIN ANALYZE before and after. Look for Seq Scan + big Rows Removed by Filter .
```
Composite (a, b) : usable for a , and a + b . Not for b alone.
```
Column order: equality columns first, then the sort or range column.
Not used when: low selectivity, function on the column, like '%x' , stale stats.
Partial index: create index ... where status = 'PENDING' . Tiny and fast.
Unique partial index = a business rule the database enforces.
Index-only scan when the index holds all needed columns.
After a bulk load: ANALYZE .
PKs and UNIQUE get indexes automatically. Foreign key columns do not.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Explain an index using the textbook picture
Read a plan and say what each line means
Decide the column order for a given query
Explain when a partial index is the right choice
Explain why a query can be slow right after a bulk load
77Beyond Core Java
C H A P T E R 9 zqzq09_transactionsqzqz
Transactions and isolation
Money leaves one account and must arrive in another. Either both happen or
neither does. Everything in this chapter grows from that one sentence.
Part 3 · Databases, properly ⏱ 4 hours
I N T H I S C H A P T E R
The problem
🎬 P I C T U R E T H I S The UPI transfer that stopped halfway
Asha sends Ravi ₹200. In the database that is two changes:
 Take 200 from Asha's balance
 Add 200 to Ravi's balance
Now suppose the server loses power between step 1 and step 2. Asha's money is gone. Ravi
never received it. Two hundred rupees have vanished from the world.
No amount of careful Java prevents this, because the failure is not in the logic. It is a crash at the
worst possible moment. What you need is a way to tell the database: "these two changes are one
unit. Do both, or do neither."
That unit is a transaction.
```
begin; -- start the unit
```
```
update accounts set balance = balance - 200 where id = 1;
```
```
update accounts set balance = balance + 200 where id = 2;
```
```
commit; -- make it all permanent, together
```
```
If anything goes wrong before commit , you (or the database, after a crash) issue rollback , and it is as
```
if nothing ever happened.
This was tested for real from Java: debit Asha, then throw an exception before the credit, then roll back.
rolled back: crash between debit and credit
account 1 = 1000 <- unchanged, the debit was undone
account 2 = 500 <- unchanged
The problem
ACID the four promises
```
Autocommit: the mode you are in without knowing
```
What can go wrong when transactions overlap
The four isolation levels
MVCC how PostgreSQL does it
Which level should you use?
Keep transactions short
Practice
Interview questions
78Beyond Core Java
```
ACID: the four promises
```
A transaction gives you four guarantees. Interviewers ask for the letters. Make sure you can explain
each with an example, not just name it.
LETTER PROMISE IN THE UPI STORY
Atomicity All of it happens, or none of it Debit and credit both happen, or neither
```
Consistency The data obeys its rules before and after A check (balance >= 0) is never left
```
violated
Isolation Transactions running together do not corrupt each
other
Two transfers at once behave sensibly
Durability Once committed, it survives a crash After "success", a power cut cannot undo
it
💡 K E Y I D E A The hard one is the I
Atomicity and durability are handled completely by the database: you get them by typing begin
and commit . Isolation is different. It comes in levels, each level allows different strange
behaviours, and choosing wrong gives you bugs that only appear under load. The rest of this
chapter is about isolation.
```
Autocommit: the mode you are in without knowing
```
If you do not say begin , every single statement is its own tiny transaction that commits immediately.
That is autocommit, and it is the default in psql , in JDBC, everywhere.
So these two update s, run without begin , are two separate transactions. A crash between them loses
money. Grouping statements is something you must ask for.
What can go wrong when transactions overlap
Before the levels, meet the problems they prevent. Open two SQL shells side by side and try each one.
That is the only way this sticks.
✍ YO U R T U R N Two terminals
Run docker exec -it tiffin-db psql -U postgres -d tiffinbox in two terminal windows. Call
them A and B. Create the table once:
```
create table accounts (id int primary key, owner text, balance int not null,
```
```
version int not null default 0);
```
```
insert into accounts values (1, 'Asha', 1000, 0), (2, 'Ravi', 500, 0);
```
79Beyond Core Java
1. Dirty read
Reading data that another transaction has changed but not yet committed. If that transaction rolls back,
you acted on something that never existed.
TIME TRANSACTION A TRANSACTION B
```
1 begin;
```
```
2 update accounts set balance = 1 where id = 1;
```
```
3 select balance ... id = 1; → sees 1?
```
```
4 rollback; (the 1 never happened)
```
PostgreSQL never allows this, at any isolation level. In the real test, A saw 1000 at step 3. You will still
be asked about it, because other databases can allow it.
2. Non-repeatable read
You read a row twice in one transaction and get different answers, because someone committed a
change in between.
TIME TRANSACTION A TRANSACTION B
```
1 begin;
```
```
2 select balance ... id = 1; → 1000
```
```
3 update accounts set balance = 700 where id = 1; (commits)
```
```
4 select balance ... id = 1; → 700
```
```
5 commit;
```
Real output at the default level:
A first read : 1000
A second read: 700
Is that a bug? It depends. If A is building a report whose totals must agree with each other, yes.
3. Phantom read
```
You run the same query twice and new rows appear (or vanish), because someone inserted or deleted
```
rows that match your WHERE .
"Count orders above ₹500" returns 12, then 13, inside one transaction.
4. Lost update
The one that actually costs companies money. It is the count++ bug from chapter 6, with rows.
80Beyond Core Java
```
TIME REQUEST A (WITHDRAW 300) REQUEST B (WITHDRAW 500) BALANCE IN DB
```
1 reads balance  1000 1000
2 reads balance  1000 1000
3 computes 1000  300  700 1000
4 computes 1000  500  500 1000
5 update ... set balance = 700 700
6 update ... set balance = 500 500
Run for real with two connections:
after two withdrawals of 300 and 500 from 1000: balance = 500
₹800 was withdrawn. The balance dropped by 500. Asha just received ₹300 for free, and nothing
raised an error.
⚠ WATC H O U T Read this twice
The lost update happens because the application read a value, calculated in Java, and wrote back
the result. Both requests calculated from the same stale number. This is the single most common
concurrency bug in backend code, and chapter 10 is mostly about preventing it.
The four isolation levels
```
The SQL standard defines four levels. Higher levels prevent more problems and cost more (more
```
```
waiting, or more transactions being rejected and retried).
```
LEVEL DIRTYREAD
NON-
REPEATABLE
READ
PHANTOM READ NOTES
Read
uncommitted
possible possible possible In PostgreSQL it behaves
as read committed
Read
committed
prevented possible possible PostgreSQL's default
Repeatable
read
prevented prevented possible in the standard,
prevented in PostgreSQL
MySQL InnoDB's default
Serializable prevented prevented prevented As if transactions ran one
at a time
Setting it:
```
begin isolation level repeatable read;
```
-- ... statements ...
```
commit;
```
81Beyond Core Java
Read committed, in one sentence
Each statement sees the data as it was committed at the moment that statement started.
Two statements in the same transaction can therefore see different data. That is the non-repeatable
read you watched above. It is the default because it rarely surprises people in simple cases and never
makes readers wait.
Repeatable read, in one sentence
The whole transaction sees the data as it was at the moment of its first query.
It works from a frozen snapshot. Real output with A at repeatable read:
A first read : 1000
```
(B commits a change to 700)
```
A second read: 1000 <- A still sees its snapshot
And if A now tries to update that row, which someone else changed after A's snapshot was taken:
```
ERROR: could not serialize access due to concurrent update
```
PostgreSQL refuses, because A would be writing based on stale information. A must roll back and try
again. That refusal is the database detecting the lost update for you.
Serializable, in one sentence
The result is guaranteed to be the same as if the transactions had run one after another, in
some order.
It catches a subtler bug that repeatable read misses, called write skew.
🎬 P I C T U R E T H I S Two riders, one rule
TiffinBox has a rule: at least one rider must stay on duty. Two riders, R1 and R2, are both on duty.
Both tap "go off duty" at the same moment.
Each request checks: "how many riders are on duty? Two. Good, so I may leave." Each then
updates its own row to off duty.
Neither touched the other's row, so there is no lost update. Yet the result breaks the rule: zero
riders on duty.
Tested for real at both levels:
```
REPEATABLE READ: A ok, B ok -> riders on duty: 0 (rule broken!)
```
```
SERIALIZABLE: A ok, B fails with
```
"could not serialize access due to read/write
```
dependencies among transactions" -> riders on duty: 1 (rule kept)
```
82Beyond Core Java
Serializable noticed that each transaction's decision depended on data the other one changed, and
rejected one of them.
💡 K E Y I D E A The price of the higher levels: retries
At repeatable read and serializable, PostgreSQL does not make you wait. It lets you run and then
rejects a transaction that would break the guarantee, with SQLSTATE 40001 . Your application must
catch that and run the whole transaction again. Code that uses these levels without a retry loop is
incomplete.
```
MVCC: how PostgreSQL does it
```
How can one transaction read "the past" while another writes the present? The answer has a scary
name and a simple idea.
MVCC stands for multi-version concurrency control.
🎬 P I C T U R E T H I S The shared document with version history
Think of a Google Doc with version history. While you read yesterday's version, a colleague is
typing in today's. Neither of you blocks the other, because you are looking at different versions of
the same document.
In PostgreSQL an UPDATE does not overwrite a row. It writes a new version of the row and marks the
old one as expired. Every version records which transaction created it and which one expired it.
Row v1
balance 1000 | created by
tx 100 | expired by tx 205
➜
Row v2
balance 700 | created by tx
205 | still live
A transaction that started before tx 205 committed still sees v1. Newer ones see v2.
Each transaction has a snapshot: a list of which other transactions it is allowed to see. Reading a row
means picking the newest version visible in your snapshot.
What this buys you:
CONSEQUENCE MEANING
Readers never block
writers
A long report does not stop orders being placed
Writers never block
readers
Updating a row does not stop others reading it
Writers still block writers Two transactions cannot update the same row at the same time. The second
waits.
Old versions pile up A background job called vacuum clears versions nobody can see any more
83Beyond Core Java
📌 R E M E M B E R
In PostgreSQL, a plain SELECT never waits for a lock and never makes anyone else wait. Only
writes to the same row queue up.
Which level should you use?
SITUATION SENSIBLE CHOICE
```
Ordinary request handling Read committed (the default), plus explicit locking where a row
```
```
is read then changed (chapter 10
```
A report that needs one consistent picture Repeatable read
A rule spanning several rows that must
```
never break (the riders)
```
Serializable with a retry loop, or an explicit lock on something
shared
Most production systems run at read committed and handle the dangerous spots deliberately, with the
techniques in the next chapter. You should be able to explain the higher levels, and reach for them when
a problem like write skew appears.
Keep transactions short
A transaction holds resources while it is open: a database connection, locks on rows it changed, and
old row versions that vacuum cannot clean up.
⚠ WATC H O U T Never do slow things inside a transaction
Do not call another company's API, send an email, or wait for user input while a transaction is
open. If that call takes ten seconds, your locks are held for ten seconds, a connection is tied up for
ten seconds, and every request that needs those rows queues behind you. Do the database work,
commit, then make the slow call.
Practice
1 Two statements are run in psql without begin : a debit and a credit. The server crashes after the
first. What is the state of the data?
```
2 At read committed, transaction A runs select sum(amount) from orders twice, 5 seconds apart.
```
Can the two results differ?
3 A developer sets repeatable read to avoid lost updates. In testing, some requests now fail with
"could not serialize access due to concurrent update". Is the database broken?
84Beyond Core Java
4 Explain why this is unsafe even inside a transaction at read committed:
```
begin;
```
```
select balance from accounts where id = 1; -- app reads 1000
```
-- app computes 1000 - 300 in Java
```
update accounts set balance = 700 where id = 1;
```
```
commit;
```
5 In PostgreSQL, does a long-running SELECT block someone else's UPDATE on the same rows?
Interview questions
Q What is a transaction?
A group of operations treated as a single unit. Either all of them take effect or none do, and other
transactions do not see a half-finished state.
Q Explain ACID.
```
Atomicity: all or nothing. Consistency: constraints hold before and after. Isolation: concurrent
```
transactions do not interfere in ways the isolation level forbids. Durability: committed data survives a
crash.
Q What are the isolation levels and what does each prevent?
Read uncommitted allows dirty reads. Read committed prevents dirty reads. Repeatable read also
prevents non-repeatable reads. Serializable also prevents phantoms and behaves as if transactions
ran one at a time. PostgreSQL's default is read committed, and its repeatable read also prevents
phantoms.
Q What is a dirty read, a non-repeatable read and a phantom read?
A dirty read sees another transaction's uncommitted change. A non-repeatable read gets different
values reading the same row twice. A phantom read gets a different set of rows running the same
query twice, because rows were inserted or deleted.
Q What is a lost update?
Two transactions read the same value, each computes a new value from it, and both write. The
second write overwrites the first, so one change disappears. It is prevented by doing the change
atomically in SQL, by locking the row with SELECT ... FOR UPDATE , by optimistic locking with a
version column, or by a higher isolation level with retries.
Q What is MVCC?
Multi-version concurrency control. Updates create new versions of rows instead of overwriting, and
each transaction reads the versions visible to its snapshot. As a result readers and writers do not
block each other. Old versions are removed later by vacuum.
Q What is write skew?
Two transactions each read overlapping data, make a decision based on it, and then update different
rows, so neither overwrites the other, yet together they break a rule. For example two doctors both
going off call because each saw the other was on call. Only serializable isolation or an explicit lock
prevents it.
85Beyond Core Java
Q Why should transactions be short?
They hold a connection, row locks and old row versions for as long as they are open. Long
transactions cause other requests to wait, exhaust the connection pool and prevent cleanup. In
particular, network calls should not happen inside a transaction.
Cheat sheet · Transactions
begin ... commit / rollback . Without begin every statement autocommits.
ACID Atomic, Consistent, Isolated, Durable.
```
Problems: dirty read, non-repeatable read, phantom read, lost update, write skew.
```
```
Read committed PG default): each statement sees the latest committed data.
```
Repeatable read: the whole transaction sees one snapshot. Conflicting writes fail with 40001.
```
Serializable: as if one at a time. Also stops write skew. Needs retries.
```
MVCC updates create new row versions. Readers and writers never block each other. Writers of the
same row do.
Lost update comes from read in app → calculate → write.
Keep transactions short. No network calls inside.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Explain each ACID letter with the UPI example
Draw the lost-update timeline with two requests
Say in one sentence what read committed guarantees, and what repeatable read guarantees
Explain MVCC using the version-history picture
Explain write skew with the two riders
86Beyond Core Java
C H A P T E R 1 0 zqzq10_lockingqzqz
Locking, queues and idempotency
Two requests want the same row at the same time. This chapter is the toolbox
for that moment, and it is where senior interviews are won.
Part 3 · Databases, properly ⏱ 5 hours, over two sittings
I N T H I S C H A P T E R
Where we are
Chapter 6 showed the lost update in Java memory. Chapter 9 showed it in the database: two
withdrawals of 300 and 500 from ₹1000 left a balance of 500.
This chapter gives you five tools to stop it, then builds two things real systems are made of: a job
queue in a database table, and idempotent APIs that survive a customer tapping "Pay" twice.
TOOL IDEA IN ONE LINE
1. Atomic update Let the database do the arithmetic
2. SELECT ... FOR UPDATE Lock the row before you read it
3. Optimistic locking Do not lock. Detect the clash when writing.
4. SKIP LOCKED If it is locked, take a different row
5. Unique constraints Let the database refuse the duplicate
All results below are from real runs with two or three connections against PostgreSQL 16.
Tool 1: the atomic update
The lost update came from reading in Java, calculating, and writing a fixed number. So do not read at
all.
-- BROKEN: Java read 1000, computed 700, then wrote the number 700
```
update accounts set balance = 700 where id = 1;
```
-- SAFE: the database reads and writes in ONE step, holding the row lock
```
update accounts set balance = balance - 300 where id = 1;
```
Where we are
Tool 1 the atomic update
```
Tool 2 SELECT ... FOR UPDATE (pessimistic
```
```
locking)
```
Tool 3 optimistic locking
Tool 4 SKIP LOCKED and the job queue
Deadlocks in the database
Tool 5 unique constraints, and idempotency
Putting it together: which tool when?
Practice
Interview questions
87Beyond Core Java
An UPDATE locks the row it changes until the transaction ends. If a second UPDATE arrives for the same
row, it waits, then re-reads the current value and applies its own change on top.
Real run: A withdraws 300 and holds its transaction open for 1.5 seconds. B withdraws 500.
B waited 1.5s
```
balance: 200 <- 1000 - 300 - 500. Correct.
```
You can even put the business rule in the same statement:
update accounts set balance = balance - 300
```
where id = 1 and balance >= 300; -- only if there is enough money
```
-- Then check how many rows were updated: 1 = success, 0 = insufficient funds.
💡 K E Y I D E A Reach for this first
If the change can be written as a single SQL statement, it is the simplest and fastest fix. No extra
locks, no version columns. You need the other tools only when the decision is too complicated for
one statement.
```
Tool 2: SELECT ... FOR UPDATE (pessimistic locking)
```
Sometimes you really must read the row, run Java logic on it, and then write. Then you need to stop
anyone else changing it between your read and your write.
🎬 P I C T U R E T H I S Putting your bag on the seat
In a train's general coach you spot an empty seat. If you just look at it and go to fetch your
luggage, someone else sits down. So you put your bag on it first. Now it is visibly taken, and others
move on or wait.
SELECT ... FOR UPDATE is the bag on the seat. It reads the row and locks it until your transaction
ends.
```
begin;
```
```
select balance from accounts where id = 1 for update; -- read + lock
```
-- ... Java logic: check limits, calculate fees ...
```
update accounts set balance = 700 where id = 1;
```
```
commit; -- lock released
```
Real run: A locks the row and takes 1.2 seconds to finish. B runs the same select ... for update .
```
A: read 1000
```
B got 700 after 1.2s
B waited until A committed, and then read the new value, 700, not the stale 1000. B's calculation is now
based on the truth. The lost update is impossible.
This is called pessimistic locking: you assume a clash will happen, so you lock in advance.
88Beyond Core Java
Two variations
```
select ... for update nowait; -- do not wait. Fail at once if locked.
```
-- ERROR: could not obtain lock on row in relation "accounts"
```
select ... for update skip locked; -- do not wait. Pretend locked rows do not exist.
```
NOWAIT is for "tell the user to try again" situations. SKIP LOCKED gets its own section below, because it
is special.
⚠ WATC H O U T The lock lasts until the transaction ends
FOR UPDATE outside a transaction is pointless: with autocommit the lock is released the instant the
statement finishes. And inside a transaction, the longer you take, the longer everyone else waits.
Lock late, commit early.
Tool 3: optimistic locking
🎬 P I C T U R E T H I S The shared Google Sheet
Two people download the same spreadsheet, edit it offline, and upload it. Without any check, the
second upload silently wipes out the first person's work.
A smarter system stamps each download with a version number. When you upload, it checks: "is
the file still at the version you downloaded?" If someone else uploaded in the meantime, your
upload is rejected and you are told to refresh.
Nobody was ever blocked. A clash was simply detected at the moment of saving.
Add a version column. Every update checks it and increments it.
R E V I S I O N C A R D Optimistic locking in SQL
-- 1. Read the row AND its version. No lock is taken.
```
select balance, version from accounts where id = 1; -- 1000, version 0
```
-- 2. Java calculates the new balance: 700.
-- 3. Write ONLY IF the version is still what we read. Bump it.
update accounts
set balance = 700,
```
version = version + 1
```
where id = 1
```
and version = 0; -- <- the whole trick is this line
```
-- 4. Check the number of rows updated:
-- 1 -> we won. Nobody changed it in between.
-- 0 -> someone else got there first. Our data is stale.
-- Reload and retry, or tell the user "this was changed, refresh".
Real run: A and B both read balance 1000, version 0 . A writes 700. B tries to write 500.
89Beyond Core Java
```
A: 1 row updated
```
```
B: 0 rows updated <- B's "where version = 0" no longer matches
```
```
final: balance 700, version 1
```
B's stale write was refused. Nothing was lost.
Pessimistic or optimistic?
```
PESSIMISTIC ( FOR UPDATE ) OPTIMISTIC (VERSION COLUMN)
```
Attitude "A clash is likely. Lock first." "A clash is rare. Check when
saving."
Others must wait? Yes No
On a clash The second one waits, then proceeds The second one fails and must
retry
Holds database locks while
the user thinks?
```
Yes (bad for long edits) No
```
Best for Hot rows with frequent clashes: a wallet, a
stock counter
Rare clashes: editing a profile, a
form open for minutes
```
In JPA @Lock(PESSIMISTIC_WRITE) @Version
```
💡 K E Y I D E A How they map to HTTP
Optimistic failures usually become 409 Conflict: "someone else changed this, please reload". That
is a perfectly good answer for a user editing a record. It is a poor answer for a payment, where you
would rather wait a few milliseconds and succeed. That difference often decides which tool to use.
Tool 4: SKIP LOCKED and the job queue
Now the pattern that powers background work in a huge number of real systems.
The problem
TiffinBox must send an SMS for each order. Sending is slow and can fail, so the request does not send it
directly. It inserts a row into a jobs table, and worker processes pick jobs up and do them.
There are several workers. Two workers must never take the same job, or the customer gets two
```
messages (or two refunds).
```
```
create table jobs (
```
id bigserial primary key,
type text not null,
status text not null default 'PENDING',
```
run_at timestamptz not null default now(), -- do not run before this
```
locked_until timestamptz, -- the "lease"
locked_by text,
attempts int not null default 0
```
);
```
90Beyond Core Java
Attempt 1 plain FOR UPDATE
Each worker runs: "give me the oldest pending job, and lock it."
```
select id from jobs where status = 'PENDING' order by id limit 1 for update;
```
Real run with two workers:
A got job 1
B got job 2, after waiting 1.0 s
It is correct: they got different jobs. But look at B. It queued behind A, waited a full second for A to
commit, and only then moved on to job 2. With ten workers, nine are standing in line behind the first.
You have ten workers and the speed of one.
Attempt 2 SKIP LOCKED
select id from jobs where status = 'PENDING' order by id limit 1
```
for update skip locked;
```
A got job 1
B got job 2 <- immediately. No waiting.
SKIP LOCKED says: "if a row is locked by someone else, act as if it is not there, and give me the next
one."
💡 K E Y I D E A The mental model
A row lock gives correctness: only one worker can hold a row. SKIP LOCKED gives throughput:
nobody waits for a row they were never going to get. Remember both halves. Interviewers ask
"what would happen without SKIP LOCKED?" and the answer is "still correct, just slow, because
workers queue".
🔬 G O I N G D E E P E R Why B got job 2 even without SKIP LOCKED
After B finished waiting, PostgreSQL re-checked the WHERE clause against the row's new version.
Job 1 was now RUNNING , so it no longer matched status = 'PENDING' , and B moved on to the next
row. This re-check is a feature of the read committed level. It is why the first version is correct, and
it is a detail that impresses interviewers.
The claim query, all in one statement
A real worker claims a batch and marks it as taken in a single statement, so the lock is held only for an
instant.
R E V I S I O N C A R D Claiming jobs safely
update jobs
set status = 'RUNNING',
```
locked_by = 'worker-1',
```
```
locked_until = now() + interval '30 seconds', -- the lease (explained below)
```
91Beyond Core Java
```
attempts = attempts + 1
```
```
where id in (
```
select id
from jobs
```
where (status = 'PENDING' and run_at <= now()) -- ready to run
```
```
or (status = 'RUNNING' and locked_until < now()) -- or abandoned
```
order by run_at, id
limit 2
for update skip locked -- lock my rows, skip rows others hold
```
)
```
```
returning id; -- tell me which ones I got
```
Three workers running this at the same instant, on six pending jobs:
worker-3: [1, 4]
worker-1: [5, 6]
worker-2: [2, 3]
Six jobs, three workers, no job claimed twice, nobody waited.
```
Leases: what if a worker dies?
```
Worker 2 claims job 3, marks it RUNNING , and then the server crashes. Job 3 is RUNNING forever.
Nobody will ever pick it up.
🎬 P I C T U R E T H I S The library book
A library does not lend a book forever. It lends it until a due date. If you do not return or renew it by
then, the library treats the book as available again.
A lease is that due date. A worker does not own a job. It borrows it until locked_until . If the
worker finishes, it marks the job done. If the worker dies, the lease simply expires and the claim
```
query (look at its second or line) picks the job up again.
```
Real run: job 1's lease is set to one second in the past, then a new worker runs the claim.
```
reclaimed: job 1 (locked_by is now worker-9, attempts = 2)
```
⚠ WATC H O U T Leases create duplicates. That is the deal.
Suppose worker A is not dead, just slow. Its lease expires. Worker B reclaims the job and does it.
Then A finishes and does it too. The job ran twice.
You cannot have both "never lose a job when a worker crashes" and "never run a job twice". Real
systems choose at-least-once: every job runs one or more times. So the work itself must be safe
to repeat, which is the idempotency section below.
You can also stop the slow worker from overwriting the new owner's result. Give each claim a fresh
random claim token, and make the final update conditional: ... where id = ? and claim_token =
? . A worker whose token no longer matches updates zero rows and knows it lost the job.
92Beyond Core Java
The shape of a good worker
TX 1
claim jobs, set lease ➜
No transaction
do the slow work HTTP,
SMS
➜ TX 2record the result
 Claim in a short transaction, and commit.
 Do the slow work outside any transaction. Never hold a database transaction open across a
network call.
 Record the outcome in a second short transaction: done, or failed with a later run_at .
Retries with backoff and jitter
When a job fails, try again, but not immediately and not forever.
```
ATTEMPT WAIT BEFORE NEXT TRY (BASE 30 S, DOUBLING)
```
1 30 s
2 1 min
3 2 min
4 4 min
... capped at, say, 1 hour
This is exponential backoff: wait longer each time, so a struggling service gets room to recover.
Add jitter: randomise each wait by 20%. Without it, a thousand jobs that failed during the same outage
all retry at the same second and knock the service over again the moment it comes back. After a fixed
number of attempts, mark the job DEAD and alert a human.
Deadlocks in the database
The two-doors story from chapter 6 happens with rows too.
TIME TRANSACTION A TRANSACTION B
```
1 update accounts ... where id = 1 (locks row 1
```
```
2 update accounts ... where id = 2 (locks row 2
```
3 update accounts ... where id = 2 → waits for B
4 update accounts ... where id = 1 → waits for A
PostgreSQL notices the circle after about a second and kills one of the transactions. Real output:
```
A: ERROR: deadlock detected
```
```
B: ok
```
Two things to do about it:
93Beyond Core Java
 Prevent: always lock rows in a consistent order. For a transfer, lock the smaller account id first,
whatever the direction.
```
 Survive: treat deadlock detected SQLSTATE 40P01 ) as a signal to retry the whole transaction.
```
Tool 5: unique constraints, and idempotency
🎬 P I C T U R E T H I S Tapping "Pay" twice
You are paying ₹320 on a patchy 4G connection. You tap Pay. The spinner spins. Nothing. You tap
again.
What actually happened: the first request reached the server and succeeded. Only the response
got lost on the way back. Your second tap is a brand new request, and a naive server charges you
again.
The user did nothing wrong, and neither did the network. Networks lose responses. Any client with
a retry will send duplicates. The server must be built to expect that.
An operation is idempotent if doing it twice has the same effect as doing it once.
OPERATION IDEMPOTENT?
"Set the status to DELIVERED" Yes. Again and again, it is still DELIVERED.
"Add 320 to the total" No. Each repeat adds more.
"Create a payment" No, unless you make it so.
The idempotency key
```
The client generates a random unique key once per intended action (not per attempt) and sends it with
```
every retry of that action, usually in an Idempotency-Key header. The server stores it in a column with a
unique constraint.
R E V I S I O N C A R D Idempotent insert
-- idempotency_key has a UNIQUE constraint.
```
insert into payments (order_id, amount, status, idempotency_key)
```
```
values (5, 320, 'SUCCESS', 'tap-777')
```
```
on conflict (idempotency_key) do nothing
```
```
returning id;
```
-- Rows returned?
-- 1 row -> this is the first time. We created the payment. Charge the card.
-- 0 rows -> we have seen this key before. Do NOT charge again.
-- Look up the existing payment and return ITS result.
Real run: two requests with the same key, at the same instant.
tap 1: inserted, id = 3
tap 2: no row inserted
payments in table: 1
94Beyond Core Java
💡 K E Y I D E A Why the unique index must do the deciding
You might think: "first select to see if the key exists, then insert ". That is check-then-act. Two
taps arriving together both find nothing and both insert. Only a unique constraint, checked by the
database at the moment of insert, is safe under a race. This is the same lesson as
ConcurrentHashMap.putIfAbsent in chapter 6.
⚠ WATC H O U T Same key, different request
```
If a key arrives again with a different body (another amount, another order), that is a client bug.
```
Returning the old result would hide it. Compare the stored request with the new one, and reject a
mismatch with an error such as 422. Storing the body as jsonb makes "is it the same request?"
easy to check, because key order and spacing stop mattering.
Unique constraints as business rules
Go back to the partial unique index from chapter 8. It is the same weapon:
RULE CONSTRAINT THAT ENFORCES IT UNDER ANY RACE
```
A payment is created once per client action unique (idempotency_key)
```
```
One delivery per event per endpoint unique (event_id, endpoint_id)
```
A staff member serves one customer at a
time
```
unique (staff_id) where status in
```
```
('CALLED','SERVING')
```
A token number is used once per queue per
day
```
unique (queue_id, service_date, number)
```
Your Java check gives a friendly error message in the normal case. The constraint guarantees
correctness in the abnormal one. Use both.
Putting it together: which tool when?
SITUATION TOOL
The change is simple arithmetic on one row Atomic update: set x = x - ?
Read a row, run Java logic, write it back, and clashes are
common
FOR UPDATE
```
Same, but clashes are rare, or a human is editing Optimistic locking ( version )
```
Many workers taking items from a shared list FOR UPDATE SKIP LOCKED
"This must exist only once" Unique constraint + ON CONFLICT
A rule across several rows Serializable with retry, or lock one shared
parent row
Work must survive a crash Lease with an expiry time
95Beyond Core Java
SITUATION TOOL
Clients may retry Idempotency key
Practice
1 A coupon can be used 100 times in total. The code does: read used_count , check < 100 , then
update coupons set used_count = ? where id = ? with the new number. Rewrite it so it cannot
oversell.
```
2 Ten workers run select ... where status = 'PENDING' order by id limit 1 for update (no SKIP
```
LOCKED. Is any job processed twice? How does the system behave?
3 A worker claims a job with a 30-second lease. The job needs to call an API that sometimes takes
45 seconds. What goes wrong, and name two fixes.
4 Two requests update the same product. Request A stock then price. Request B price then stock
```
(stored in two different rows). Occasionally one fails with "deadlock detected". Why, and how do
```
you fix it?
5 Your payment API uses an idempotency key. A client sends key K1 with amount 320, then later
sends key K1 with amount 950. What should the server do?
6 A profile page is open for editing for several minutes at a time. Which locking strategy fits, and
what does the user see on a clash?
Interview questions
Q What is the difference between optimistic and pessimistic locking?
```
Pessimistic locking takes a lock when reading ( SELECT ... FOR UPDATE ) so nobody else can change
```
the row until the transaction ends. Others wait. Optimistic locking takes no lock: it stores a version
number and makes the update conditional on that version, so a clash is detected at write time and the
loser retries. Pessimistic suits frequent conflicts on hot rows. Optimistic suits rare conflicts and long
user edits.
Q What does SELECT ... FOR UPDATE do?
It reads rows and takes a row-level lock on each, held until the transaction commits or rolls back.
Other transactions that try to update, delete or lock those rows wait. It is used to make a read-then-
write sequence safe.
Q What does SKIP LOCKED do, and where is it used?
It makes a locking read ignore rows that are already locked by other transactions instead of waiting
for them. It is used to build work queues on a table: each worker claims different rows at once, with
no waiting and no double processing.
Q How would you build a job queue on a database table?
A jobs table with status, run time and a lease expiry. Workers claim a batch with UPDATE ... WHERE id
```
IN (SELECT ... FOR UPDATE SKIP LOCKED) RETURNING , setting a lease. They do the work outside the
```
transaction, then record success or schedule a retry with backoff. A job whose lease has expired can
be claimed again, which gives at-least-once processing, so handlers must be idempotent.
96Beyond Core Java
Q What is a lease, and why not just mark the job as taken?
A lease is ownership with an expiry time. If the worker crashes, the lease runs out and another worker
can take the job. A plain "taken" flag would leave the job stuck forever after a crash.
Q What is idempotency and how do you implement it for a payment API?
An operation is idempotent if repeating it has the same effect as doing it once. The client sends a
unique idempotency key per logical action, and the server stores it under a unique constraint. An
INSERT ... ON CONFLICT DO NOTHING tells the server whether this is the first time. On a repeat, it
returns the stored result without charging again. A repeated key with a different payload is rejected.
Q What is the difference between at-least-once and exactly-once delivery?
At-least-once means a message is delivered one or more times: nothing is lost, but duplicates can
occur. Exactly-once delivery over an unreliable network is not achievable in general, because the
sender cannot tell a lost message from a lost acknowledgement. Systems get the effect of exactly-
once by combining at-least-once delivery with idempotent processing.
Q How do deadlocks happen in a database and how do you handle them?
Two transactions each hold a row lock the other needs, typically from updating rows in different
orders. The database detects the cycle and aborts one transaction. Prevent them by locking rows in a
consistent order and keeping transactions short, and handle the remaining cases by retrying the
aborted transaction.
Q Why is "check if it exists, then insert" unsafe?
Two concurrent requests can both run the check before either inserts, both see nothing, and both
insert. The check and the act must be one atomic step, which a unique constraint with ON CONFLICT
provides.
Q Why should the HTTP call in a worker be outside the database transaction?
A transaction holds a connection and row locks. A remote call can take seconds or hang. Keeping the
transaction open during it would exhaust the connection pool and block other transactions that need
those rows.
97Beyond Core Java
Cheat sheet · Locking and patterns
Lost update = read in app, calculate, write. Fix with one of:
```
update ... set x = x - ? where ... and x >= ? (atomic)
```
```
select ... for update (pessimistic: others wait)
```
```
update ... where version = ? then check rows updated (optimistic: loser retries)
```
```
nowait = fail at once if locked. skip locked = act as if locked rows are absent.
```
```
Queue claim: update jobs set ... where id in (select id ... for update skip locked)
```
returning id
Row lock = correctness. skip locked = throughput.
```
Lease = ownership with an expiry. Survives crashes. Causes duplicates.
```
So processing is at-least-once, and handlers must be idempotent.
```
Worker shape: claim TX  slow work (no TX  record TX.
```
Retry with exponential backoff + jitter, then mark DEAD .
Idempotency key + unique constraint + on conflict do nothing .
```
Deadlock: lock in a consistent order, and retry on 40P01 .
```
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Name the five tools and one situation for each
Explain what changes when SKIP LOCKED is removed from a queue query
Write the claim query from memory
Explain why leases mean jobs can run twice, and what you do about it
Explain the "tap Pay twice" problem and its fix end to end
98Beyond Core Java
C H A P T E R 1 1 zqzq11_jdbcqzqz
JDBC
Before Hibernate and Spring, there is JDBC the plain way Java talks to a
database. Everything else is built on top of it, so understanding it removes a lot
of magic.
Part 3 · Databases, properly ⏱ 2 hours
I N T H I S C H A P T E R
Why learn JDBC if Spring hides it?
Spring Data JPA will write most of your queries for you. So why learn the layer underneath?
Because when something goes wrong, the error comes from underneath. "Connection is not available",
"could not serialize access", "transaction is read-only": these are JDBC-level events. And because
```
some things (bulk inserts, special PostgreSQL features) are simply easier in plain SQL.
```
Your code ➜
Spring Data
JPA
repositories
➜
Hibernate
objects to
SQL
➜
JDBC
the standard
API
➜
Driver
PostgreSQL's
jar
➜ Database
Every database call you ever make from Java passes through JDBC.
```
JDBC is a set of interfaces in the JDK  java.sql ): Connection , PreparedStatement , ResultSet . Each
```
database vendor ships a driver jar that implements them. Your code uses the interfaces, so it does not
depend on PostgreSQL's classes. That is why the driver had runtime scope back in chapter 1.
The five steps
R E V I S I O N C A R D A complete JDBC query
```
import java.sql.*;
```
```
public class JdbcQuery {
```
```
public static void main(String[] args) throws SQLException {
```
```
String url = "jdbc:postgresql://localhost:5432/tiffinbox";
```
// └ protocol └ host └ port └ database
// try-with-resources CLOSES everything automatically, in reverse
// order, even if an exception is thrown. Forgetting to close a
// connection is how applications run out of them.
```
try (Connection con = DriverManager.getConnection(url, "postgres", "secret")) {
```
Why learn JDBC if Spring hides it?
The five steps
SQL injection: the most famous security bug
Transactions in JDBC
```
Batching: many rows in one trip
```
Connection pools
Practice
Interview questions
99Beyond Core Java
// The ? is a PLACEHOLDER. The value is sent separately from the SQL.
String sql = "select id, status, amount from orders "
- "where customer_id = ? order by id";
```
try (PreparedStatement ps = con.prepareStatement(sql)) {
```
```
ps.setLong(1, 1L); // fill placeholder number 1 (they start at 1!)
```
```
try (ResultSet rs = ps.executeQuery()) { // run it
```
```
// next() moves to the following row and returns false at the end
```
```
while (rs.next()) {
```
```
long id = rs.getLong("id");
```
```
String status = rs.getString("status");
```
```
java.math.BigDecimal amount = rs.getBigDecimal("amount");
```
```
System.out.println(id + " " + status + " " + amount);
```
```
}
```
```
}
```
```
}
```
```
}
```
```
}
```
```
}
```
// Output on the TiffinBox data:
// 1 DELIVERED 250.00
// 2 DELIVERED 400.00
// 3 CANCELLED 180.00
METHOD USE FOR RETURNS
```
executeQuery() SELECT A ResultSet
```
```
executeUpdate() INSERT , UPDATE , DELETE The number of rows affected
```
💡 K E Y I D E A That row count is useful
```
Remember update ... where id = ? and version = ? from the last chapter? executeUpdate()
```
returning 0 is how your Java code learns it lost the optimistic-locking race.
SQL injection: the most famous security bug
🤔 PAU S E A N D P R E D I C T
A login search is built by gluing strings together:
```
String sql = "select count(*) from customers where name = '" + input + "'";
```
The user types this as their name: x' OR '1'='1
What query actually reaches the database, and how many of the 5 customers match?
100Beyond Core Java
✅ A N S W E R
The database receives:
```
select count(*) from customers where name = 'x' OR '1'='1'
```
'1'='1' is always true, so every row matches. Run for real against the TiffinBox data:
string concatenation: 5 rows <- the attacker sees everyone
```
PreparedStatement: 0 rows <- treated as a strange name, nobody matches
```
The user's text became part of the command. With more imagination the same trick deletes tables or
dumps passwords.
A PreparedStatement sends the SQL and the values separately. The database first understands the
query shape, then receives the values as pure data. Whatever the user types can never become SQL.
📌 R E M E M B E R
Never build SQL by concatenating user input. Always use ? placeholders. This applies to JPA
@Query too: use :name parameters, never string concatenation.
Transactions in JDBC
By default a JDBC connection is in autocommit mode: every statement commits on its own. To group
statements, switch it off.
R E V I S I O N C A R D A JDBC transaction, the manual way
```
try (Connection con = DriverManager.getConnection(url, user, pass)) {
```
```
con.setAutoCommit(false); // BEGIN: from now on, I decide when to commit
```
```
try (PreparedStatement debit = con.prepareStatement(
```
```
"update accounts set balance = balance - ? where id = ?");
```
```
PreparedStatement credit = con.prepareStatement(
```
```
"update accounts set balance = balance + ? where id = ?")) {
```
```
debit.setInt(1, 200); debit.setInt(2, 1);
```
```
debit.executeUpdate();
```
// If anything throws here, we jump to the catch block...
```
credit.setInt(1, 200); credit.setInt(2, 2);
```
```
credit.executeUpdate();
```
```
con.commit(); // COMMIT: both changes become permanent together
```
```
} catch (Exception e) {
```
```
con.rollback(); // ROLLBACK: undo everything since BEGIN
```
```
throw e;
```
```
}
```
```
}
```
101Beyond Core Java
Look at how much ceremony that is: switch off autocommit, try, commit, catch, rollback, close. Every
method that touches the database would need it. Hold that thought. In chapter 19 a single annotation,
@Transactional , will generate exactly this code around your method. When you know what it
generates, its rules stop being mysterious.
```
Batching: many rows in one trip
```
Inserting 10,000 rows one by one means 10,000 network round trips. A batch queues them and sends
them together.
```
String sql = "insert into customers (name, phone, city) values (?, ?, ?)";
```
```
try (PreparedStatement ps = con.prepareStatement(sql)) {
```
```
for (Customer c : customers) {
```
```
ps.setString(1, c.name());
```
```
ps.setString(2, c.phone());
```
```
ps.setString(3, c.city());
```
```
ps.addBatch(); // queue it, do not send yet
```
```
}
```
```
int[] counts = ps.executeBatch(); // send them all in one go
```
```
}
```
The lesson is bigger than this API the number of round trips to the database is often what makes
code slow, not the amount of data. You will see this again as the "N1 problem" in chapter 17.
Connection pools
Opening a database connection is expensive: a network handshake, authentication, a new process on
the PostgreSQL server. It can take tens of milliseconds. Doing that for every request would be like
buying a new phone for every call.
🎬 P I C T U R E T H I S The office cab pool
A company does not buy a car for each employee trip. It keeps a pool of ten cabs. You take one,
use it, and return it for the next person. If all ten are out, you wait at the gate.
A connection pool keeps a set of open connections ready. Your code borrows one, uses it, and returns
it. Spring Boot uses a pool called HikariCP automatically.
SETTING DEFAULT MEANING
maximum-pool-size 10 Most connections that can be open at once
connection-timeout 30 s How long a request waits for a free connection before failing
102Beyond Core Java
⚠ WATC H O U T Pool exhaustion
With a pool of 10, an eleventh request that needs the database must wait until someone returns a
```
connection. If every connection is stuck (a slow query, or a transaction held open during a slow
```
```
HTTP call), requests pile up and then fail with:
```
HikariPool-1 - Connection is not available, request timed out after 30000ms
When you see this, the usual cause is not "the pool is too small". It is something holding
connections for too long. This is the practical reason behind "keep transactions short" and "no
network calls inside a transaction".
💡 K E Y I D E A A bigger pool is rarely the answer
PostgreSQL uses a whole process per connection, so hundreds of connections make the database
slower, not faster. A small pool with short transactions beats a large pool with long ones.
Practice
1 What is wrong here?
```
Connection con = DriverManager.getConnection(url, user, pass);
```
```
PreparedStatement ps = con.prepareStatement("select * from orders");
```
```
ResultSet rs = ps.executeQuery();
```
```
while (rs.next()) { /* ... */ }
```
```
2 ps.setString(0, "Asha"); What happens?
```
3 A method runs two updates. Autocommit is on. The second throws. What is in the database?
4 Under load your service logs "Connection is not available, request timed out". The pool size is 10.
A colleague suggests raising it to 200. What would you check first?
Interview questions
Q What is JDBC?
The standard Java API for talking to relational databases. It defines interfaces such as Connection ,
PreparedStatement and ResultSet . Each database provides a driver that implements them.
Q What is the difference between Statement and PreparedStatement?
A Statement runs a SQL string as is. A PreparedStatement has placeholders and receives values
separately, which prevents SQL injection, handles quoting and types correctly, and lets the database
reuse the query plan.
Q How does a PreparedStatement prevent SQL injection?
The query text with placeholders is sent and parsed first. The parameter values are sent afterwards
as data, so they can never change the structure of the query, whatever characters they contain.
103Beyond Core Java
Q How do you manage a transaction in plain JDBC?
```
Call setAutoCommit(false) on the connection, run the statements, then commit() . In a catch block
```
```
call rollback() . All statements must use the same connection.
```
Q What is a connection pool and why is it needed?
A cache of open database connections that are borrowed and returned. Creating a connection is
slow, so reusing them makes requests much faster, and the pool also limits how many connections
the application opens.
Q What happens when the pool is exhausted?
Threads that request a connection wait up to the configured timeout, then fail. It usually indicates
long-running queries or transactions, or leaked connections, not that the pool is too small.
Cheat sheet · JDBC
```
Connection → PreparedStatement → ResultSet . Close all three (try-with-resources).
```
Placeholders ? are numbered from 1.
```
executeQuery() for SELECT. executeUpdate() returns rows affected.
```
Never concatenate user input into SQL.
```
Transaction: setAutoCommit(false) → work → commit() / rollback() .
```
```
addBatch() + executeBatch() for bulk writes. Fewer round trips = faster.
```
HikariCP default pool size is 10. Exhaustion means something holds connections too long.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Write a query with a PreparedStatement and try-with-resources from memory
Explain SQL injection with the ' OR '1'='1 example
Write a manual JDBC transaction with commit and rollback
Explain what a connection pool is and what "exhausted" means
104Beyond Core Java
C H A P T E R 1 2 zqzq12_flywayqzqz
Flyway and database migrations
Your code has Git. Your database schema needs version control too. Flyway is
how the tables on every laptop and server end up identical.
Part 3 · Databases, properly ⏱ 45 minutes
I N T H I S C H A P T E R
The problem
🎬 P I C T U R E T H I S "Did you run my SQL?"
You add a phone column to the customers table on your laptop and write code that uses it. You
push the code. Your teammate pulls it, runs the app, and gets column "phone" does not exist .
You send them the ALTER TABLE on WhatsApp. A week later the same thing happens on the test
server. A month later nobody remembers which of the eleven SQL snippets have been run on
production.
The code is in Git and the same for everyone. The database structure is not. It is wherever
someone last remembered to run something.
A migration tool fixes this. You write each change to the database as a numbered SQL file, committed
to Git with the code. When the app starts, the tool runs any files that this particular database has not
seen yet.
How Flyway works
 Migration files live in src/main/resources/db/migration .
```
 Each file is named V<number>__<description>.sql (two underscores).
```
 On startup, Flyway looks in a table it manages, flyway_schema_history , to see which versions have
already run.
 It runs the missing ones, in order, and records them.
src/main/resources/db/migration/
├── V1__create_customers_and_orders.sql
├── V2__add_payments.sql
└── V3__add_index_on_orders_customer.sql
The problem
How Flyway works
The one rule
Flyway versus letting Hibernate create tables
Changing a big table safely
Practice
Interview questions
105Beyond Core Java
App starts ➜ Flyway readsflyway_schema_history➜ "V1 and V2 aredone" ➜ Runs V3 only ➜ App continues
R E V I S I O N C A R D Migration files
-- V1__create_customers_and_orders.sql
```
create table customers (
```
id bigserial primary key,
name text not null,
phone text not null unique,
city text not null
```
);
```
```
create table orders (
```
id bigserial primary key,
```
customer_id bigint not null references customers(id),
```
status text not null,
```
amount numeric(10,2) not null check (amount > 0),
```
```
created_at timestamptz not null default now()
```
```
);
```
-- V2__add_order_version_for_optimistic_locking.sql
-- A LATER change is a NEW file. Never go back and edit V1.
```
alter table orders add column version bigint not null default 0;
```
```
create index idx_orders_customer_created on orders (customer_id, created_at desc);
```
In a Spring Boot project you only need the dependency. Flyway runs automatically before the
application starts using the database.
<dependency>
<groupId>org.flywaydb</groupId>
<artifactId>flyway-core</artifactId>
</dependency>
<dependency>
<groupId>org.flywaydb</groupId>
<artifactId>flyway-database-postgresql</artifactId>
</dependency>
106Beyond Core Java
The one rule
⚠ WATC H O U T Never edit a migration that has already run anywhere
Flyway stores a checksum of each file it has run. If you change V1 after it ran on a teammate's
machine or on a server, Flyway sees that the file no longer matches what it ran, and refuses to
```
start:
```
Migration checksum mismatch for migration version 1
This is a safety feature. An edited V1 would mean different databases have different structures
while all claiming to be "at version 1".
To change something, always add a new migration. Made a typo in V3? Write V4 that fixes it.
On your own laptop, during early development, before anyone else has run it, you may edit a migration
```
and recreate the database ( docker compose down -v ). After you push, it is frozen.
```
Flyway versus letting Hibernate create tables
Hibernate has a setting, spring.jpa.hibernate.ddl-auto , that can create or alter tables from your entity
classes.
SETTING WHAT IT DOES USE
create-drop /
update
Hibernate guesses the schema from entities Throwaway experiments only
validate Hibernate checks the tables match the entities
and fails if not
With Flyway. The professional
setup.
none Hibernate does nothing Also fine with Flyway
update is tempting and dangerous: it never drops or renames anything, it cannot create a partial index
or a check constraint the way you want, and you have no record of what it changed. With Flyway +
validate , you write the schema, and Hibernate tells you at startup if your entities disagree with it.
Changing a big table safely
Some changes lock a table while they run. On a table with millions of rows, that can freeze the
application.
CHANGE SAFE? NOTES
Add a nullable column Yes Instant
Add a column with a constant default Yes Instant on modern PostgreSQL
create index Blocks writes while
building
Use create index concurrently on
large live tables
107Beyond Core Java
CHANGE SAFE? NOTES
Rename or drop a column that running
code still uses
Breaks the app Do it in steps across several releases
You do not need to master zero-downtime migrations as a fresher. You do need to know that "just alter
the table" is not always free.
Practice
```
1 You name a file V2_add_payments.sql (one underscore). What happens?
```
2 V1 to V5 have run in production. You notice a column in V2 should have been not null . What do
you do?
3 Two developers both add a V7 migration on different branches. What happens when both are
merged?
4 Why is ddl-auto=validate a good partner for Flyway?
Interview questions
Q What is a database migration tool and why use one?
A tool that applies versioned schema changes in order and records which have run. It keeps every
environment's database structure in step with the code, makes changes repeatable and reviewable in
Git, and removes manual SQL scripts.
Q How does Flyway know which migrations to run?
It keeps a flyway_schema_history table with the version, description and checksum of each migration
it has applied. On startup it compares that with the files on the classpath and runs the ones with
higher versions.
Q What happens if you modify an applied migration?
Its checksum no longer matches the recorded one, and Flyway fails validation at startup. Changes
must be made in a new migration.
Q Why not use Hibernate's ddl-auto=update in production?
It is not reviewable or repeatable, it only adds things and never removes or renames, it cannot
express many constraints and index types, and a mistake in an entity silently changes the production
schema.
Cheat sheet · Flyway
```
Files: src/main/resources/db/migration/V<n>__<description>.sql (two underscores).
```
Runs pending versions in order at startup. History in flyway_schema_history .
Never edit an applied migration. Add a new one.
Pair with spring.jpa.hibernate.ddl-auto=validate .
Indexes on big live tables: create index concurrently .
108Beyond Core Java
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Name a migration file correctly
Explain what the checksum protects against
Explain why ddl-auto=update is not for real projects
109Beyond Core Java
C H A P T E R 1 3 zqzq13_httpqzqz
HTTP and REST
Every app on your phone talks to a server using the same simple conversation.
Learn that conversation properly and half of "backend development" stops
being mysterious.
Part 4 · How the web talks ⏱ 4 hours
I N T H I S C H A P T E R
The conversation
🎬 P I C T U R E T H I S The restaurant
You sit at a table. You cannot walk into the kitchen. You talk to a waiter.
You make a request: "One masala dosa, less spicy, table 7." The waiter takes it to the kitchen and
comes back with a response: your dosa, or "sorry, we are out of batter", or "that item is not on our
menu".
Three things are true of this system, and of HTTP
 You always start. The kitchen never sends food you did not order.
 Each order stands alone. The waiter does not remember your last visit unless you remind them.
 The reply always tells you how it went, even when it brings no food.
```
HTTP is the agreed format of those requests and responses between a client (browser, mobile app,
```
```
another server) and a server.
```
What a request really looks like
It is just text. This is a real request to create an order:
The conversation
What a request really looks like
```
Methods: what do you want to do?
```
Status codes: how did it go?
Headers you will actually meet
REST a style for designing APIs
Calling another service from Java
Webhooks and HMAC signatures
Real-time updates: polling, SSE and WebSocket
CORS in two minutes
Practice
Interview questions
110Beyond Core Java
POST /api/orders HTTP/1.1 <- method, path, version
```
Host: api.tiffinbox.in <- headers: extra information
```
Content-Type: application/json
```
Authorization: Basic YXNoYTpwYXNzMTIz
```
<- blank line ends the headers
```
{"customerId": 1, "amount": 320.50} <- body (optional)
```
And the real response from the lab application used in this book:
HTTP/1.1 201 Created <- status code and its meaning
```
Location: /api/orders/9 <- headers
```
Content-Type: application/json
```
{"id":9,"customerName":"Asha","status":"PLACED","amount":320.50,
```
```
"createdAt":"2026-11-22T19:48:39.587435046Z"}
```
PART REQUEST RESPONSE
First line Method + path Status code
Headers Who I am, what I am sending, what I accept What I am sending back, where to find it
```
Body Data for the server (optional) The result (optional)
```
✍ YO U R T U R N See it with your own eyes
curl is a command-line HTTP client. The -v flag prints the full conversation.
curl -v https://api.github.com/users/octocat
```
Find the request line, the request headers (lines starting with > ), the status line and the response
```
```
headers (lines starting with < ).
```
```
Methods: what do you want to do?
```
METHOD MEANING HAS A BODY? SAFE? IDEMPOTENT?
GET Read something No Yes Yes
POST Create something, or trigger an action Yes No No
PUT Replace something completely Yes No Yes
PATCH Change part of something Yes No Not guaranteed
DELETE Remove something Rarely No Yes
Two words in that table matter a lot:
```
Safe: it does not change anything on the server. A GET must never create, modify or delete.
```
Browsers, caches and crawlers repeat GET s freely.
```
Idempotent: doing it twice has the same effect as doing it once. You met this word in chapter 10.
```
111Beyond Core Java
🤔 PAU S E A N D P R E D I C T
A mobile app sends DELETE /api/orders/7 . The response is lost on a bad network, so the app
retries. Is that dangerous? What about retrying POST /api/orders ?
✅ A N S W E R
```
Retrying DELETE is fine. After the first one, order 7 is gone. The second finds nothing to delete (and
```
usually returns 404. The end state is the same.
Retrying POST is dangerous. Each POST creates a new order. The customer gets two lunches and two
bills. This is exactly why POST endpoints that involve money accept an Idempotency-Key header.
💡 K E Y I D E A PUT versus POST
PUT /api/customers/7 says "make customer 7 look exactly like this". Send it five times, and
customer 7 looks like that. Idempotent. POST /api/customers says "add a new customer". Send it
five times, and you have five customers. Not idempotent.
Status codes: how did it go?
The first digit tells you the family. Learn the families first.
FAMILY MEANING WHO IS AT FAULT
2xx It worked Nobody
3xx Look somewhere else Nobody
```
4xx You (the client) did something wrong The caller
```
```
5xx I (the server) failed The server
```
The ones you must know by heart:
CODE NAME USE IT WHEN
200 OK A normal successful read or update
201 Created A new resource was created. Add a Location header
pointing to it.
```
204 No Content Success, and there is nothing to send back (often after
```
```
DELETE )
```
400 Bad Request The request is malformed or fails validation
401 Unauthorized "I do not know who you are." Missing or wrong credentials.
403 Forbidden "I know who you are, and you may not do this."
404 Not Found That resource does not exist
112Beyond Core Java
CODE NAME USE IT WHEN
```
409 Conflict The request clashes with the current state (paying an already
```
```
paid order, an optimistic-lock failure)
```
410 Gone It existed once and is permanently removed
```
422 Unprocessable Content Well-formed, but it makes no sense (same idempotency key
```
```
with a different body)
```
429 Too Many Requests You are being rate limited. Often has a Retry-After header.
500 Internal Server Error An unexpected bug on the server
502 / 503 /
504
Bad Gateway / Unavailable /
Gateway Timeout
A server in the chain is down, overloaded or too slow
⚠ WATC H O U T 401 versus 403
The names are confusing. 401 really means unauthenticated: log in and try again. 403 means
```
unauthorised: logging in again will not help, you lack permission. Real results from the lab app:
```
no credentials -> 401
wrong password -> 401
user "asha" on an admin page -> 403
admin on the admin page -> 200
💡 K E Y I D E A Why the right code matters
Other programs act on the code without reading your message. A client retries a 503 and does not
retry a 400 . A monitoring tool alerts on 5xx and ignores 4xx . A webhook sender stops calling a
```
URL that answers 410 . Returning 200 with {"error": "failed"} in the body breaks all of that.
```
Headers you will actually meet
HEADER DIRECTION MEANING EXAMPLE
Content-Type Both The format of the body application/json
Accept Request The format I would like back application/json
Authorization Request My credentials Bearer eyJ... or Basic
YXNo...
Location Response Where the new thing lives /api/orders/9
Retry-After Response Wait this long before retrying 120
Idempotency-Key Request "This is the same action as before" 7f3c...
Cache-Control Response Whether and how long this may be
cached
no-store
113Beyond Core Java
HEADER DIRECTION MEANING EXAMPLE
WWW-
Authenticate
Response Sent with 401 how to authenticate Basic realm="Realm"
```
REST: a style for designing APIs
```
REST is not a technology. It is a set of habits for designing an HTTP API so that it is predictable.
Someone who has never seen your API should be able to guess most of it.
1. URLs name things (nouns), methods say what to do
```
BAD (VERBS IN URLS) GOOD
```
POST /createOrder POST /api/orders
GET /getOrderById?id=9 GET /api/orders/9
POST /deleteOrder?id=9 DELETE /api/orders/9
GET /getOrdersOfCustomer?c=1 GET /api/customers/1/orders
The same five patterns cover most resources:
REQUEST MEANING SUCCESS CODE
GET /api/orders List orders 200
GET /api/orders/9 Get one order 200
POST /api/orders Create an order 201  Location
PUT /api/orders/9 Replace order 9 200
DELETE /api/orders/9 Delete order 9 204
Some things really are actions, not things: paying, cancelling, retrying. A common, accepted pattern is a
sub-path: POST /api/orders/9/pay .
2. Filter, sort and page with query parameters
GET /api/orders?customerId=1&status=DELIVERED&page=0&size=20&sort=createdAt,desc
Never return an unbounded list. A table that has 20 rows today has 20 lakh next year, and one request
will pull them all into memory. Always page.
3. The server keeps no memory of the conversation
Stateless means each request carries everything needed to handle it, including who the caller is. The
server does not rely on remembering your previous request.
Why it matters: with ten copies of your server behind a load balancer, request 1 may hit server A and
request 2 server B. If nothing depends on server memory, any server can handle any request, and you
can add or remove servers freely.
114Beyond Core Java
4. Errors have one consistent shape
Do not invent a new error format per endpoint. There is a standard, Problem Details RFC 9457, and
Spring supports it out of the box. Real error responses from the lab app:
```
{
```
"type": "about:blank",
"title": "Bad Request",
"status": 400,
"detail": "Some fields are invalid",
"instance": "/api/orders",
```
"errors": {
```
"amount": "amount must be at least 1",
"customerId": "customerId is required"
```
}
```
```
}
```
```
{
```
"type": "about:blank",
"title": "Conflict",
"status": 409,
"detail": "Only a PLACED order can be paid, this one is PAID",
"instance": "/api/orders/5/pay"
```
}
```
Chapter 16 shows the few lines of Spring code that produce these.
5. Version it
Once other people depend on your API, you cannot freely change it. Put a version in the path
```
( /api/v1/orders ) so a future, different v2 can live beside it.
```
Calling another service from Java
Your server is often a client too: it calls a payment gateway, an SMS provider, another team's service.
Java has a good built-in HTTP client since Java 11.
R E V I S I O N C A R D java.net.http.HttpClient, with timeouts
```
import java.net.URI;
```
```
import java.net.http.*;
```
```
import java.time.Duration;
```
// Build ONE client and reuse it. It manages connections for you.
```
HttpClient client = HttpClient.newBuilder()
```
```
.connectTimeout(Duration.ofSeconds(2)) // max time to ESTABLISH a connection
```
```
.build();
```
```
HttpRequest request = HttpRequest.newBuilder(URI.create("https://sms.example.com/send"))
```
```
.timeout(Duration.ofSeconds(1)) // max time to wait for the RESPONSE
```
```
.header("Content-Type", "application/json")
```
```
.POST(HttpRequest.BodyPublishers.ofString("{\"to\":\"98260...\",\"text\":\"Hi\"}"))
```
```
.build();
```
```
try {
```
```
// send() BLOCKS until the response arrives (fine on a virtual thread).
```
115Beyond Core Java
```
HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
```
```
int status = response.statusCode(); // 200, 429, 503 ...
```
```
String body = response.body();
```
```
String retryAfter = response.headers().firstValue("Retry-After").orElse(null);
```
```
} catch (HttpTimeoutException e) {
```
// The server was too slow. We do NOT know whether it processed the request!
```
} catch (java.io.IOException e) {
```
// Network failure: connection refused, reset, DNS problem ...
```
}
```
A real run against a test server that sleeps for 3 seconds, with a 1-second timeout:
```
200 {"status":"up"} application/json <- a fast endpoint
```
```
HttpTimeoutException: request timed out after 1002 ms <- the slow one
```
⚠ WATC H O U T No timeout means "wait forever"
By default, many HTTP clients wait indefinitely. One slow dependency then freezes a thread. Then
another. Within minutes every thread in your server is stuck waiting for someone else's broken
service, and your service is down too.
Every outgoing call needs a timeout. This is one of the most important operational rules in
backend work.
What a timeout really tells you
Read the comment in the catch again. A timeout means you did not get an answer. It does not mean
the other side did nothing. The SMS may well have been sent.
So "just retry" is only safe when the call is idempotent. This is the same lesson as the Pay button, seen
from the other side: now you are the client who must send an idempotency key.
Which failures are worth retrying?
RESULT RETRY? WHY
```
Timeout, connection error Yes (if idempotent) Probably temporary
```
500 , 502 , 503 , 504 Yes, with backoff The server had trouble
429 Yes, after Retry-After You were told when to come back
400 , 422 No Your request is wrong. It will be wrong again.
401 , 403 No Fix the credentials
404 No It is not there
410 No, and stop for good It is permanently gone
116Beyond Core Java
Webhooks and HMAC signatures
Sometimes the other system needs to tell you something: "the payment succeeded", "the delivery
failed". Polling them every second is wasteful. Instead you give them a URL, and they POST to it when
something happens. That is a webhook: an API call in the reverse direction.
🎬 P I C T U R E T H I S Is this letter really from the bank?
A letter arrives saying "your loan is approved, please pay the processing fee to this account".
Anyone can print a letter with a bank's logo. What makes a real one trustworthy is the seal and
signature that only the bank can produce.
Your webhook URL is public. Anyone on the internet can POST a fake "payment succeeded" to it.
You need a seal.
The seal is an HMAC signature. Both sides know a shared secret. The sender computes a fingerprint
of the message using that secret, and sends the fingerprint in a header. The receiver computes the
same fingerprint and compares.
Sender
secret + timestamp +
body
➜ HMACSHA256 ➜ Signature header ➜
Receiver
recomputes and
compares
R E V I S I O N C A R D Signing and verifying a webhook
```
import java.nio.charset.StandardCharsets;
```
```
import java.security.MessageDigest;
```
```
import java.util.HexFormat;
```
```
import javax.crypto.Mac;
```
```
import javax.crypto.spec.SecretKeySpec;
```
```
static String sign(String secret, String message) throws Exception {
```
```
Mac mac = Mac.getInstance("HmacSHA256");
```
```
mac.init(new SecretKeySpec(secret.getBytes(StandardCharsets.UTF_8), "HmacSHA256"));
```
```
return HexFormat.of().formatHex(mac.doFinal(message.getBytes(StandardCharsets.UTF_8)));
```
```
}
```
// ---- SENDER ----
```
String secret = "whsec_demo_secret"; // known only to both sides
```
```
String timestamp = "1795000000"; // seconds since 1970, sent in a header
```
```
String body = "{\"orderId\":5,\"status\":\"DELIVERED\"}";
```
// Sign the timestamp AND the exact raw body together.
```
String signature = sign(secret, timestamp + "." + body);
```
// -> c8e733e757d3087ad9c98ba72f65a9bd52bc41328bb8e91ddcea150e7e57f30d
// ---- RECEIVER ----
```
// 1. Reject if the timestamp is older than, say, 5 minutes (stops REPLAYS).
```
// 2. Recompute from the RAW bytes received, not from re-serialised JSON.
```
String expected = sign(secret, timestampHeader + "." + rawBody);
```
// 3. Compare in CONSTANT TIME. Never use String.equals for secrets.
```
boolean genuine = MessageDigest.isEqual(
```
```
expected.getBytes(StandardCharsets.UTF_8),
```
```
signatureHeader.getBytes(StandardCharsets.UTF_8));
```
117Beyond Core Java
```
Change one character of the body (order 5 to order 6 and the signature becomes completely different:
```
```
original: c8e733e757d3087ad9c98ba72f65a9bd52bc41328bb8e91ddcea150e7e57f30d
```
```
tampered: b168609002de38c3812f45a1c7d95faee583c57fbc4e49e942677f8e2ec5fb0d
```
An attacker who does not know the secret cannot produce the right signature for their fake message.
DETAIL WHY
Sign the timestamp
too
A captured genuine request cannot be replayed next week. Its timestamp is old, and
changing the timestamp breaks the signature.
Use the raw body Parsing JSON and writing it again may reorder keys or change spacing, which changes
the bytes and so the signature
Constant-time
comparison
equals returns at the first different character. An attacker can measure tiny time
differences to guess the signature character by character.
Receivers
deduplicate
Senders retry, so you will get the same event twice. Use the event id as an
idempotency key.
Real-time updates: polling, SSE and WebSocket
HTTP's rule is "the client always starts". So how does a live order-tracking page update itself?
TECHNIQUE HOW IT WORKS DIRECTION GOOD FOR
Polling Client asks "anything new?" every
few seconds
Client → server,
repeatedly
Simple cases. Wasteful: most
answers are "no".
SSE Server-Sent
```
Events)
```
Client opens one request. Server
keeps it open and writes events
down it.
Server → client
only
Live feeds, dashboards,
notifications, order tracking
WebSocket Connection is upgraded to a two-way
channel
Both ways Chat, multiplayer games,
collaborative editing
R E V I S I O N C A R D Server-Sent Events in Spring
@RestController
```
public class BoardStream {
```
// Many threads touch this list: read on every broadcast, changed rarely.
```
// Exactly the job for CopyOnWriteArrayList (chapter 6).
```
```
private final List<SseEmitter> viewers = new CopyOnWriteArrayList<>();
```
```
// The browser opens this once with: new EventSource("/api/public/kitchen/stream")
```
```
@GetMapping(path = "/api/public/kitchen/stream",
```
```
produces = MediaType.TEXT_EVENT_STREAM_VALUE)
```
```
public SseEmitter subscribe() {
```
```
SseEmitter emitter = new SseEmitter(30 * 60 * 1000L); // keep open up to 30 min
```
```
viewers.add(emitter);
```
// Remove the viewer however the connection ends.
```
emitter.onCompletion(() -> viewers.remove(emitter));
```
118Beyond Core Java
```
emitter.onTimeout(() -> viewers.remove(emitter));
```
```
emitter.onError(error -> viewers.remove(emitter));
```
```
return emitter; // the HTTP response stays OPEN
```
```
}
```
// Called by your own code whenever an order changes.
```
public void broadcast(String orderStatus) {
```
```
for (SseEmitter viewer : viewers) {
```
```
try {
```
```
viewer.send(SseEmitter.event().name("order-updated").data(orderStatus));
```
```
} catch (IOException | IllegalStateException gone) {
```
```
viewers.remove(viewer); // that browser went away
```
```
}
```
```
}
```
```
}
```
```
}
```
⚠ WATC H O U T This breaks with two servers
The viewers list lives in the memory of one server. Run two copies behind a load balancer and an
order updated on server A is never pushed to the browsers connected to server B. The fix is a
shared channel that all servers listen to, such as Redis pub/sub or PostgreSQL LISTEN/NOTIFY .
Knowing this limit, and saying it before you are asked, is what makes an answer sound
experienced.
CORS in two minutes
Your React app runs at http://localhost:5173 . Your API runs at http://localhost:8080 . Different port
means a different origin, and browsers block JavaScript from reading responses from another origin
unless that server explicitly allows it.
The server allows it by sending a header:
Access-Control-Allow-Origin: http://localhost:5173
That is all CORS is: the server telling the browser "pages from this origin may call me".
💡 K E Y I D E A CORS is a browser rule, not server security
curl , Postman and other servers ignore CORS completely. It protects users in browsers from
malicious websites. It does not protect your API. That is the job of authentication.
Practice
```
1 Pick the status code: (a) the JSON body is missing a required field. (b) a valid login tries to open
```
```
another user's order. (c) the order id does not exist. (d) the client tries to cancel an order that was
```
```
already delivered. (e) an unexpected NullPointerException in your code.
```
2 A client calls POST /api/payments and gets a timeout. Is it safe to retry? What would make it safe?
3 What is wrong with this API design? GET /api/deleteCustomer?id=7
119Beyond Core Java
4 Your service calls a slow partner API with no timeout. Describe what happens to your service
when the partner hangs.
5 A webhook receiver verifies the HMAC but never checks the timestamp. What attack is possible?
6 You need a page that shows a kitchen's live order list to 50 screens. Polling, SSE or WebSocket?
Interview questions
Q What is the difference between PUT and POST?
POST creates a new resource or triggers an action, and repeating it repeats the effect. PUT replaces
the resource at a known URL with the given representation and is idempotent: repeating it leaves the
same state.
Q What is the difference between PUT and PATCH?
PUT replaces the whole resource, so omitted fields are cleared. PATCH applies a partial change to
only the fields sent.
Q What does idempotent mean? Which HTTP methods are idempotent?
Performing the request many times has the same effect on the server as performing it once. GET ,
PUT , DELETE , HEAD and OPTIONS are idempotent. POST is not, and PATCH is not guaranteed to be.
Q What is the difference between 401 and 403?
401 means the request is not authenticated: credentials are missing or invalid. 403 means the caller is
authenticated but not allowed to perform this action.
Q What does stateless mean in REST?
The server does not keep client session state between requests. Each request contains everything
needed to process it. This lets any server instance handle any request, which makes scaling and
recovery simple.
Q What makes an API RESTful?
Resources are identified by URLs using nouns, standard HTTP methods express the operation, status
codes report the outcome, representations such as JSON are exchanged, and the interaction is
stateless.
Q Why must every outgoing HTTP call have a timeout?
Without one a slow or hung dependency blocks the calling thread indefinitely. Under load, all threads
become blocked and the calling service fails as well. A timeout bounds the damage and lets the caller
fall back or retry.
Q When is it safe to retry a failed request?
```
When the operation is idempotent, either by nature ( GET , PUT , DELETE ) or because the request
```
carries an idempotency key, and the failure was temporary: a timeout, a connection error, 5xx or 429.
Client errors such as 400 should not be retried.
120Beyond Core Java
Q How do you secure a webhook endpoint?
Verify an HMAC signature computed over the raw body and a timestamp using a shared secret,
compare it in constant time, reject old timestamps to prevent replays, deduplicate by event id, and
use HTTPS.
Q What is the difference between SSE and WebSocket?
SSE is a one-way stream from server to client over ordinary HTTP, with automatic reconnection built
into browsers. WebSocket is a full two-way channel after a protocol upgrade. SSE is simpler and
enough for feeds and notifications. WebSocket suits interactive, bidirectional use.
Q What is CORS?
A browser mechanism that blocks scripts from reading responses from a different origin unless the
server permits that origin through Access-Control-Allow-* headers. It protects users in browsers and
is not a substitute for authentication.
Cheat sheet · HTTP and REST
```
Request = method + path + headers + body. Response = status + headers + body.
```
GET safe. PUT / DELETE idempotent. POST neither.
2xx ok · 4xx caller's fault · 5xx server's fault.
```
200 OK · 201 Created (+ Location ) · 204 No Content
```
400 invalid · 401 who are you · 403 not allowed · 404 not found · 409 conflict · 422 makes no sense ·
429 slow down
REST nouns in URLs, methods as verbs, always page lists, one error format, stateless.
Outgoing calls: always a timeout. Retry only idempotent calls, only on temporary failures.
A timeout means "no answer", not "nothing happened".
```
Webhook: HMAC over timestamp + "." + rawBody , constant-time compare, reject old timestamps.
```
```
Live updates: polling (simple), SSE (server → client), WebSocket (two-way).
```
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Write out a raw HTTP request and response from memory
Give the right status code for ten everyday situations
Explain idempotency with the DELETE and POST retry example
Explain why timeouts are mandatory
Explain how an HMAC signature proves a webhook is genuine
121Beyond Core Java
C H A P T E R 1 4 zqzq14_servletsqzqz
Servlets in fifteen minutes
You will never write a servlet at work. But Spring MVC is built on top of them,
and one servlet idea, the filter, shows up in every real project.
Part 4 · How the web talks ⏱ 20 minutes
I N T H I S C H A P T E R
Why this chapter is short
Older courses spend hours on Servlets and JSP. JSP HTML pages generated on the server with Java
```
mixed in) is not used in modern API work, so this book skips it completely.
```
Servlets get fifteen minutes, because knowing what is underneath Spring answers three questions that
otherwise stay fuzzy: who calls my controller?, how does one request get one thread? and where does
security happen?
What a servlet is
A servlet is a Java class that receives an HTTP request object and writes to an HTTP response object.
That is the whole idea.
// The raw, pre-Spring way. You will not write this. Just read it once.
```
@WebServlet("/hello")
```
```
public class HelloServlet extends HttpServlet {
```
@Override
```
protected void doGet(HttpServletRequest request, HttpServletResponse response)
```
```
throws IOException {
```
```
String name = request.getParameter("name"); // read from the request
```
```
response.setStatus(200); // build the response by hand
```
```
response.setContentType("text/plain");
```
```
response.getWriter().write("Hello " + name);
```
```
}
```
```
}
```
A servlet container is the program that listens on a port, parses the raw HTTP text into those objects,
and calls the right servlet. The most common one is Tomcat, and Spring Boot ships with Tomcat
embedded inside your jar. That is why a Spring Boot app starts with java -jar and no separate server
install.
Why this chapter is short
What a servlet is
How a request reaches your controller
```
Filters: the one servlet idea you will use
```
Practice
Interview questions
122Beyond Core Java
How a request reaches your controller
Browser ➜
Tomcat
parses HTTP,
picks a thread
➜ Filtersone after another ➜
DispatcherServlet
Spring's ONE
servlet
➜ Your@RestController
 Tomcat accepts the connection and assigns the request to one thread from its pool 200 by default,
```
or a virtual thread if enabled).
```
 The request passes through a chain of filters.
 It reaches the DispatcherServlet . Spring MVC registers exactly one servlet, and this is it. It looks at
the URL and method, finds the matching controller method, converts JSON to your objects, calls
your method, and converts the result back to JSON.
 The response travels back out through the same filters in reverse.
💡 K E Y I D E A One request, one thread, start to finish
The thread that Tomcat picks runs the filters, your controller, your service and your repository
calls, and then writes the response. This is why request data in local variables is always safe, and
```
why a field in a singleton service is shared between every request at once (chapter 6.
```
```
Filters: the one servlet idea you will use
```
🎬 P I C T U R E T H I S Airport security
Before any passenger reaches any gate, they pass the same checkpoints: ticket check, bag scan,
body scan. The checkpoints do not care which flight you are on. They apply to everyone, in a fixed
order, and any one of them can turn you back.
A filter is a checkpoint that every HTTP request passes through, before and after your controller.
Filters are for things that apply across many endpoints: logging, timing, authentication, adding headers,
rate limiting.
R E V I S I O N C A R D A filter that times every request
@Component // Spring Boot registers it automatically
```
public class RequestTimingFilter extends OncePerRequestFilter {
```
```
private static final Logger log = LoggerFactory.getLogger(RequestTimingFilter.class);
```
@Override
```
protected void doFilterInternal(HttpServletRequest request,
```
HttpServletResponse response,
```
FilterChain chain)
```
```
throws ServletException, IOException {
```
```
long start = System.nanoTime(); // BEFORE the rest of the chain
```
```
try {
```
// Pass the request on: to the next filter, and finally the controller.
// If you do NOT call this, the request stops here. That is exactly
// how a security filter rejects a request.
123Beyond Core Java
```
chain.doFilter(request, response);
```
```
} finally {
```
// AFTER the controller has run and the response is ready.
```
long ms = (System.nanoTime() - start) / 1_000_000;
```
```
log.info("{} {} -> {} in {} ms",
```
```
request.getMethod(), request.getRequestURI(), response.getStatus(), ms);
```
```
}
```
```
}
```
```
}
```
📌 R E M E M B E R
```
Everything before chain.doFilter(...) runs on the way in. Everything after it runs on the way out.
```
Not calling it blocks the request.
```
Spring Security (chapter 20 is, at heart, a long chain of filters placed in front of your controllers. When
```
you add an API-key check or a login throttle to a project, you write a filter exactly like this one.
Practice
1 A filter checks for an X-API-Key header. When the key is missing it sets status 401 and returns
without calling chain.doFilter . What happens to the request?
2 Why does a Spring Boot web app not need Tomcat installed on the server?
3 A developer stores the current user's id in a field of a @Component filter to use it later in the same
request. Why is that a bug?
Interview questions
Q What is a servlet?
A Java class managed by a servlet container that handles HTTP requests and produces responses
through the HttpServletRequest and HttpServletResponse objects.
Q What is the DispatcherServlet?
The single front-controller servlet of Spring MVC. Every request goes to it, and it finds the matching
controller method, binds and converts the input, invokes the method and renders the result, usually
as JSON.
Q What is a filter and what is it used for?
A component that intercepts every request before it reaches the servlet and every response on the
way back. It is used for cross-cutting concerns such as authentication, logging, CORS and rate
limiting. Filters run in a chain, and each decides whether to pass the request on.
Q What is the difference between a filter and a Spring interceptor?
A filter belongs to the servlet container and runs before the DispatcherServlet , so it sees every
request, including ones Spring MVC does not handle. An interceptor belongs to Spring MVC and runs
around controller methods, with access to which handler was chosen.
124Beyond Core Java
Cheat sheet · Servlets
```
Servlet container Tomcat) parses HTTP and calls servlets. Spring Boot embeds it.
```
Spring MVC has one servlet: DispatcherServlet . It routes to your controllers.
One request = one thread, through filters → dispatcher → controller and back.
```
Filter = checkpoint for all requests. chain.doFilter passes it on. Not calling it blocks.
```
Spring Security is a chain of filters.
125Beyond Core Java
C H A P T E R 1 5 zqzq15_spring_coreqzqz
Spring core: beans and dependency
injection
Spring looks like magic annotations until you see the one idea underneath.
After this chapter, nothing Spring does will surprise you.
Part 5 · Spring ⏱ 3 hours
I N T H I S C H A P T E R
The problem Spring solves
Here is ordinary Java, with no framework.
```
public class OrderService {
```
// OrderService decides WHICH repository and WHICH sms client to use,
// and builds them itself.
```
private final OrderRepository repository = new PostgresOrderRepository(
```
```
new DataSource("jdbc:postgresql://localhost:5432/tiffinbox", "postgres", "secret"));
```
```
private final SmsClient sms = new TwilioSmsClient("api-key-123");
```
```
public void place(Order order) {
```
```
repository.save(order);
```
```
sms.send(order.phone(), "Order placed");
```
```
}
```
```
}
```
It works, and it has three serious problems:
PROBLEM WHY IT HURTS
Cannot be tested A unit test of place would hit a real database and send a real SMS. There is no way to
swap in fakes.
Hard-wired Want a different SMS provider in staging? You must edit and recompile this class.
Tangled
construction
Every class must know how to build everything it uses, and everything those use.
The problem Spring solves
The three words
Declaring beans, way 1 annotations on your
classes
Declaring beans, way 2 Bean methods
```
Scopes: how many objects?
```
When two beans match
```
Configuration: values from outside the code
```
```
Proxies: the idea behind the "magic"
```
What Spring Boot adds
Practice
Interview questions
126Beyond Core Java
The fix: ask, do not build
```
public class OrderService {
```
```
private final OrderRepository repository;
```
```
private final SmsClient sms;
```
// "I NEED these two things. I do not care who makes them or how."
```
public OrderService(OrderRepository repository, SmsClient sms) {
```
```
this.repository = repository;
```
```
this.sms = sms;
```
```
}
```
```
}
```
```
This is dependency injection: an object's dependencies are given to it from outside (injected), usually
```
through the constructor.
Now a test can pass in fakes, and production can pass in real ones, without touching OrderService .
But someone still has to create all the objects and hand them to each other in the right order. In a real
app that is hundreds of objects.
🎬 P I C T U R E T H I S The wedding planner
You are getting married. You could personally book the hall, the caterer, the decorator and the
band, and make sure the caterer knows the hall's address and the decorator has the hall's keys.
Or you hire a wedding planner. You tell them what you need. They find each vendor, introduce
them to each other, and make sure everyone turns up in the right order.
Spring is the wedding planner. You declare which objects exist and what each one needs. Spring
creates them all and connects them.
The three words
WORD MEANING
Bean An object that Spring creates and manages
```
Container (or
```
```
ApplicationContext )
```
The thing that holds all the beans and wires them together
Inversion of Control IoC You do not call new and connect things. The framework does it and hands
them to you. Control is "inverted".
💡 K E Y I D E A Dependency injection versus IoC
IoC is the general principle: the framework is in charge of creating and connecting objects.
Dependency injection is the technique Spring uses to do it: passing dependencies in through
constructors.
127Beyond Core Java
Declaring beans, way 1: annotations on your classes
R E V I S I O N C A R D Component scanning and constructor injection
// @Repository tells Spring: "make ONE object of this class and manage it".
@Repository
```
public class OrderRepository {
```
```
public void save(Order order) { /* ... */ }
```
```
}
```
@Component
```
public class SmsClient {
```
```
public void send(String phone, String text) { /* ... */ }
```
```
}
```
@Service
```
public class OrderService {
```
```
private final OrderRepository repository; // final: set once, never changes
```
```
private final SmsClient sms;
```
// Spring sees this constructor, looks in its container for an
// OrderRepository bean and an SmsClient bean, and passes them in.
// With a single constructor, no @Autowired annotation is needed.
```
public OrderService(OrderRepository repository, SmsClient sms) {
```
```
this.repository = repository;
```
```
this.sms = sms;
```
```
}
```
```
}
```
At startup Spring scans your packages for these annotations, builds a map of who needs what, and
creates the objects in an order that works: OrderRepository and SmsClient first, then OrderService
using them.
The four stereotype annotations all mean "this is a bean". The different names are labels for humans
```
(and a couple of extra features):
```
ANNOTATION USE ON EXTRA BEHAVIOUR
@Component Anything
general
None
@Service Business logic None. It is a label.
@Repository Data access Translates database exceptions into Spring's exception
types
@Controller /
@RestController
Web endpoints Registers request mappings
Three ways to inject, and the one to use
STYLE LOOKS LIKE VERDICT
Constructor public
```
OrderService(OrderRepository r)
```
Use this. Fields can be final , the object is never
half-built, and tests can just call new .
128Beyond Core Java
STYLE LOOKS LIKE VERDICT
Field @Autowired private
```
OrderRepository r;
```
Avoid. Cannot be final , and a test cannot set it
without reflection.
```
Setter @Autowired void setRepo(...) Rare. Only for truly optional dependencies.
```
📌 R E M E M B E R
Constructor injection, final fields. If a constructor has more than five or six parameters, the class
is doing too much.
Declaring beans, way 2: @Bean methods
You cannot put @Component on a class you did not write, like Java's HttpClient or a Clock . For those,
write a method that builds the object and mark it @Bean .
R E V I S I O N C A R D Configuration and Bean
@Configuration // "this class contains bean definitions"
```
public class AppConfig {
```
@Bean // the RETURN VALUE becomes a bean
```
public Clock clock() {
```
```
return Clock.systemUTC();
```
```
}
```
@Bean
```
public HttpClient httpClient() {
```
```
return HttpClient.newBuilder()
```
```
.connectTimeout(Duration.ofSeconds(2))
```
```
.build();
```
```
}
```
// A @Bean method can ask for other beans as parameters.
@Bean
```
public SmsClient smsClient(HttpClient httpClient, Clock clock) {
```
```
return new SmsClient(httpClient, clock);
```
```
}
```
```
}
```
💡 K E Y I D E A Why inject a Clock?
```
Code that calls Instant.now() directly cannot be tested for "what happens at midnight" or "30
```
```
minutes later". If the class receives a Clock bean and calls clock.instant() , a test can hand it a
```
fixed or adjustable clock. Small trick, large payoff, and a sign of someone who writes testable
code.
129Beyond Core Java
```
Scopes: how many objects?
```
SCOPE HOW MANY NOTES
```
singleton (default) One for the whole application Shared by every thread and every request
```
prototype A new one each time it is requested Rare
request One per HTTP request Web apps only
⚠ WATC H O U T Singletons must be stateless
Your @Service exists once. Two hundred request threads call its methods at the same time. Its
```
dependencies (repositories, clients) are fine because they are themselves thread-safe. But a field
```
like this is a bug:
@Service
```
public class OrderService {
```
```
private Order currentOrder; // SHARED by all requests. A race condition.
```
```
}
```
Keep request-specific data in method parameters and local variables. This is the Spring face of the
rule from chapter 6 no shared mutable state.
When two beans match
If two beans implement the same interface, Spring does not know which one to inject, and the
application fails to start with NoUniqueBeanDefinitionException .
```
public interface Notifier { void send(String phone, String text); }
```
@Component @Primary // "use me when nobody says otherwise"
```
class SmsNotifier implements Notifier { /* ... */ }
```
```
@Component("whatsapp")
```
```
class WhatsAppNotifier implements Notifier { /* ... */ }
```
@Service
```
class AlertService {
```
```
AlertService(@Qualifier("whatsapp") Notifier notifier) { /* asks for one by name */ }
```
```
}
```
📝 S I D E N OT E A real gotcha: bean names can clash
Every bean has a name, by default the class name with a lower-case first letter. While building the
lab project for this book, a repository interface called JobRepository was added to an app that also
used Spring Batch. Startup failed with BeanDefinitionOverrideException , because Spring Batch
already has its own bean named jobRepository . Renaming the interface fixed it. If you ever see
that exception, look for two beans that end up with the same name.
130Beyond Core Java
```
Configuration: values from outside the code
```
```
Passwords, URLs and limits must not be hard-coded. Spring Boot reads them from application.yml (or
```
```
.properties ), and lets environment variables override them.
```
# src/main/resources/application.yml
```
spring:
```
```
datasource:
```
```
url: jdbc:postgresql://localhost:5432/tiffinbox
```
```
username: postgres
```
```
password: ${DB_PASSWORD:secret} # env var DB_PASSWORD, or "secret" if unset
```
```
tiffinbox:
```
```
delivery:
```
free-above: 300
```
fee: 40
```
```
cities: [Indore, Bhopal, Pune]
```
R E V I S I O N C A R D Reading configuration: ConfigurationProperties
// One typed object for a whole group of settings.
// "free-above" in YAML maps to freeAbove in Java automatically.
```
@ConfigurationProperties(prefix = "tiffinbox.delivery")
```
```
public record DeliveryProperties(int freeAbove, int fee, List<String> cities) {}
```
// Switch on scanning for such classes, once:
@SpringBootApplication
@ConfigurationPropertiesScan
```
public class TiffinBoxApplication { /* ... */ }
```
// Then inject it like any other bean:
@Service
```
public class PriceService {
```
```
private final DeliveryProperties delivery;
```
```
public PriceService(DeliveryProperties delivery) { this.delivery = delivery; }
```
```
public int total(int food) {
```
```
return food >= delivery.freeAbove() ? food : food + delivery.fee();
```
```
}
```
```
}
```
Printed from the running lab application:
DeliveryProperties[freeAbove=300, fee=40, cities=[Indore, Bhopal, Pune]]
```
For a single value there is also @Value("${tiffinbox.delivery.fee}") int fee . Prefer
```
@ConfigurationProperties once you have more than one or two related settings: it is typed, grouped,
and can be validated at startup.
Order of precedence
When the same property is set in several places, the more specific and more external one wins:
131Beyond Core Java
application.yml
defaults in the jar ➜
application-
prod.yml
profile file
➜ Environmentvariables ➜
Command line
--
server.port=9090
Later ones override earlier ones. So the same jar runs anywhere with different settings.
SPRING_DATASOURCE_URL as an environment variable overrides spring.datasource.url . That is how the
Compose file in chapter 4 pointed the app at the db container.
Profiles
A profile is a named set of configuration: dev , test , prod .
application-dev.yml is loaded only when the dev profile is active.
```
A bean marked @Profile("dev") exists only in that profile. Handy for a fake SMS sender locally and
```
the real one in production.
Activate with SPRING_PROFILES_ACTIVE=prod or --spring.profiles.active=prod .
```
Proxies: the idea behind the "magic"
```
This section is short and it is the key to chapters 19 and 20.
🎬 P I C T U R E T H I S The receptionist
You want to see a doctor. You do not walk into the doctor's room. You go to the receptionist, who
checks your appointment, makes a note in the register, sends you in, and when you come out,
takes the payment.
The doctor only does medicine. Everything around the visit is done by the receptionist, who looks
like "the clinic" from your side.
```
When a bean needs extra behaviour around its methods (start a transaction, check a permission, cache
```
```
a result), Spring does not change your class. It creates a proxy: a wrapper object that stands in front of
```
your object.
Caller ➜ Proxybegin transaction ➜ Your real objectruns your method ➜
Proxy
commit or roll
back
➜ Caller
What gets injected into other beans is the proxy, not your object. You can see this in the lab app:
printing the class of an injected @Service that has @Transactional methods gives
TxDemoService$$SpringCGLIB...
That odd name is a subclass Spring generated at runtime. This style of adding behaviour around
```
methods is called AOP (aspect-oriented programming).
```
132Beyond Core Java
⚠ WATC H O U T The consequence you will meet in chapter 19
The proxy only works when the call comes from outside, through the proxy. If a method inside the
```
class calls another method of the same class ( this.other() ), it goes straight to the real object and
```
the receptionist never sees it. No transaction, no security check. This one fact explains the most
common Spring bug there is. Keep the receptionist picture in mind.
What Spring Boot adds
Spring is the container and its ecosystem. Spring Boot is what makes it pleasant:
FEATURE WHAT IT DOES
Starters One dependency such as spring-boot-starter-web pulls in a tested set of libraries
Auto-
configuration
"I see a PostgreSQL driver and a datasource URL, so I will create a connection pool, a
JdbcTemplate and a transaction manager for you"
Embedded
server
Tomcat inside your jar
Sensible
defaults
Works with almost no configuration, and every default can be overridden
@SpringBootApplication // = @Configuration + @EnableAutoConfiguration + @ComponentScan
```
public class TiffinBoxApplication {
```
```
public static void main(String[] args) {
```
```
SpringApplication.run(TiffinBoxApplication.class, args);
```
```
}
```
```
}
```
💡 K E Y I D E A Where to put the main class
Component scanning starts from the package of the class with @SpringBootApplication and goes
```
downwards. Put it in the root package ( com.tiffinbox ), with everything else in sub-packages
```
```
( com.tiffinbox.service , com.tiffinbox.web ). A bean in a package outside that tree is simply
```
never found, which is a classic "why is my bean null / missing?" problem.
Practice
1 Why is this hard to unit test, and how would you change it?
@Service
```
public class RefundService {
```
```
private final PaymentGateway gateway = new RazorpayGateway();
```
```
public void refund(Order o) { gateway.refund(o.getId()); }
```
```
}
```
133Beyond Core Java
2 The app fails to start with "required a single bean, but 2 were found" for Notifier . Name two
fixes.
```
3 A @Service has a field private int requestCount; incremented in a method called by a controller.
```
What is wrong?
4 spring.datasource.password is set to secret in application.yml , and the environment has
```
SPRING_DATASOURCE_PASSWORD=prod-pass . Which is used?
```
5 A class in com.utils.Helper is annotated @Component , the main class is in com.tiffinbox , and
injecting Helper fails. Why?
Interview questions
Q What is dependency injection?
A design in which an object receives the objects it depends on from outside, usually through its
constructor, instead of creating them itself. It makes classes easier to test and to reconfigure.
Q What is inversion of control?
Handing responsibility for creating and connecting objects, and for calling your code, to a framework.
In Spring the container creates beans and injects their dependencies.
Q What is a Spring bean?
An object that is instantiated, configured and managed by the Spring container.
Q What is the difference between Component, Service and Repository?
All three register a bean. @Service and @Repository are specialisations that document the role.
@Repository additionally enables translation of persistence exceptions into Spring's
DataAccessException hierarchy.
Q Why is constructor injection preferred over field injection?
Dependencies can be final and are guaranteed to be set, the object is never in a half-initialised
state, required dependencies are explicit, and tests can construct the class with plain new .
Q What is the default scope of a bean, and what does that imply?
```
Singleton: one instance per container. Because it is shared by all threads, it must not hold mutable
```
request-specific state.
Q What is the difference between Component and Bean?
@Component is placed on a class you own and found by scanning. @Bean is placed on a method inside
a @Configuration class, and the method's return value becomes the bean. It is used for classes you
cannot annotate or when construction needs logic.
Q What does SpringBootApplication do?
It combines @Configuration , @EnableAutoConfiguration and @ComponentScan , so the class is a
configuration source, auto-configuration is enabled, and components are scanned from its package
downwards.
134Beyond Core Java
Q What is auto-configuration?
Spring Boot creates beans for you based on what is on the classpath and in your properties, for
example a datasource and transaction manager when it finds a JDBC driver. Each auto-configured
bean backs off if you define your own.
Q How does Spring implement features like Transactional?
With proxies. Spring wraps the bean in a generated proxy that intercepts method calls and adds
behaviour before and after the real method. The proxy is what gets injected into other beans.
Cheat sheet · Spring core
```
Bean = object managed by Spring. Container creates and wires them.
```
Declare with @Component / @Service / @Repository / @RestController , or @Bean in
@Configuration .
Constructor injection + final fields. Always.
Default scope is singleton: keep beans stateless.
Two candidates: @Primary or @Qualifier .
```
Config: application.yml < profile file < env vars < command line.
```
@ConfigurationProperties for typed groups of settings.
```
Extra behaviour ( @Transactional , security) comes from a proxy around your bean. Calls must go
```
through the proxy.
Main class in the root package, or scanning misses your beans.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Explain dependency injection with the "ask, do not build" example
Say what a bean and the container are
Explain why a singleton service must be stateless
Explain a proxy using the receptionist picture
List the order in which configuration sources override each other
135Beyond Core Java
C H A P T E R 1 6 zqzq16_spring_restqzqz
Building REST APIs with Spring Boot
Turning the HTTP theory of chapter 13 into working endpoints: controllers,
DTOs, validation and clean error responses.
Part 5 · Spring ⏱ 3 hours
I N T H I S C H A P T E R
The layers of a Spring Boot app
Almost every Spring Boot project you open has the same three layers. Learn what belongs in each and
you can find your way around any codebase.
Controller
HTTP in, HTTP out ➜
Service
business rules +
transactions
➜ Repositorytalks to the database ➜ Database
LAYER ITS JOB MUST NOT CONTAIN
Controller Read the request, call a service, choose the
status code
Business rules, SQL
Service The actual logic: checks, calculations, the
transaction boundary
```
Anything about HTTP (no status codes, no
```
```
request objects)
```
Repository Load and save data Business decisions
💡 K E Y I D E A Why bother separating them?
Because each layer can then be tested and changed alone. The same service can be called from a
REST controller today, from a scheduled job tomorrow and from a message listener next month,
with no change. A controller that contains the business logic can only ever be reached over HTTP.
Every request and response in this chapter comes from the lab application that was built and run for
this book.
The layers of a Spring Boot app
A complete controller
```
DTOs: never expose your entities
```
Validation
Handling errors in one place
Pagination
The service behind it
Testing an endpoint by hand
Practice
Interview questions
136Beyond Core Java
A complete controller
R E V I S I O N C A R D OrderController
@RestController // every method's return value becomes the JSON body
```
@RequestMapping("/api/orders") // common URL prefix for this class
```
```
public class OrderController {
```
```
private final OrderService orders;
```
```
public OrderController(OrderService orders) { this.orders = orders; }
```
```
// POST /api/orders body: {"customerId":1,"amount":320.50}
```
@PostMapping
```
public ResponseEntity<OrderResponse> create(
```
```
@Valid @RequestBody CreateOrderRequest request) { // JSON -> object, then validate
```
```
OrderResponse created = orders.place(request);
```
// 201 Created + a Location header pointing at the new resource.
return ResponseEntity
```
.created(URI.create("/api/orders/" + created.id()))
```
```
.body(created);
```
```
}
```
```
// GET /api/orders/9 {id} in the path -> the method parameter
```
```
@GetMapping("/{id}")
```
```
public OrderResponse get(@PathVariable Long id) {
```
```
return orders.get(id); // plain return = 200 OK
```
```
}
```
// GET /api/orders?customerId=1&page=0&size=2&sort=createdAt,desc
@GetMapping
```
public Page<OrderResponse> list(@RequestParam Long customerId, Pageable pageable) {
```
```
return orders.listFor(customerId, pageable);
```
```
}
```
// POST /api/orders/5/pay an action on a resource
```
@PostMapping("/{id}/pay")
```
```
public OrderResponse pay(@PathVariable Long id) {
```
```
return orders.pay(id);
```
```
}
```
```
}
```
Where each piece of the request ends up:
ANNOTATION READS FROM EXAMPLE
@PathVariable The URL path /api/orders/ 9
@RequestParam The query string ?customerId= 1
```
@RequestBody The JSON body {"amount": 320.50}
```
@RequestHeader A header Idempotency-Key: abc
137Beyond Core Java
💡 K E Y I D E A Who turns JSON into objects?
A library called Jackson, which Spring Boot includes. It matches JSON field names to your
```
record's components (or a class's getters and setters) in both directions. You almost never call it
```
yourself.
```
DTOs: never expose your entities
```
```
A DTO (data transfer object) is a small class whose only job is to carry data across the API boundary.
```
Records are ideal for this.
R E V I S I O N C A R D Request and response DTOs
// What the client is ALLOWED to send. Nothing else can be set from outside.
```
public record CreateOrderRequest(
```
```
@NotNull(message = "customerId is required")
```
Long customerId,
```
@NotNull(message = "amount is required")
```
```
@DecimalMin(value = "1.00", message = "amount must be at least 1")
```
```
@Digits(integer = 6, fraction = 2, message = "amount can have at most 2 decimals")
```
```
BigDecimal amount) {}
```
// What the client is ALLOWED to see.
```
public record OrderResponse(Long id, String customerName, String status,
```
```
BigDecimal amount, Instant createdAt) {
```
// One place that converts an entity into its public shape.
```
public static OrderResponse from(Order o) {
```
```
return new OrderResponse(o.getId(), o.getCustomer().getName(),
```
```
o.getStatus().name(), o.getAmount(), o.getCreatedAt());
```
```
}
```
```
}
```
Why not just accept and return the Order entity directly?
RISK WHAT GOES WRONG
Over-posting A client adds "status":"PAID" to the JSON and Jackson happily sets it on your entity.
They just paid for free.
```
Leaking data Every column, including internal ones (password hash, version, cost price), goes out in
```
the response
Tight coupling Rename a database column and your public API changes with it, breaking every client
Lazy-loading
surprises
Serialising an entity walks its relationships and triggers extra queries or exceptions
```
(chapter 17
```
📌 R E M E M B E R
Entities stay inside the service layer. DTOs cross the boundary. The request DTO lists what may
come in, the response DTO what may go out.
138Beyond Core Java
Validation
Check input at the door, before it reaches your logic. Spring uses Bean Validation annotations on the
DTO, and @Valid on the controller parameter switches the check on.
ANNOTATION CHECKS
@NotNull Not null
@NotBlank A string that is not null, not empty and not only spaces
```
@Size(min = 2, max = 50) Length of a string or collection
```
```
@Min(1) / @Max(100) Whole-number bounds
```
```
@DecimalMin("1.00") Decimal bound
```
@Positive Greater than zero
@Email Looks like an email address
```
@Pattern(regexp = "\\d{10}") Matches a regular expression
```
⚠ WATC H O U T Forgetting Valid
Without @Valid on the parameter, the annotations on the DTO are silently ignored. Nothing fails,
and bad data walks straight in. This is one of the most common "but I added validation!" bugs.
Validation in the DTO covers shape: is the field present, is the number in range. Rules that need the
```
database ("does this customer exist?", "is the restaurant open?") belong in the service.
```
Handling errors in one place
Without special handling, a validation failure produces a default error and an uncaught exception
produces a 500 with a stack trace. You want one consistent format, the Problem Details shape from
chapter 13.
A @RestControllerAdvice class catches exceptions thrown from any controller.
R E V I S I O N C A R D Global exception handler
@RestControllerAdvice // applies to every controller in the app
```
public class ApiExceptionHandler {
```
// Our own exception for "that thing does not exist" -> 404
```
@ExceptionHandler(NotFoundException.class)
```
```
ProblemDetail notFound(NotFoundException e) {
```
```
return ProblemDetail.forStatusAndDetail(HttpStatus.NOT_FOUND, e.getMessage());
```
```
}
```
// Thrown by Spring when @Valid fails -> 400 with a field-by-field list
```
@ExceptionHandler(MethodArgumentNotValidException.class)
```
```
ProblemDetail invalid(MethodArgumentNotValidException e) {
```
```
ProblemDetail problem = ProblemDetail.forStatusAndDetail(
```
```
HttpStatus.BAD_REQUEST, "Some fields are invalid");
```
139Beyond Core Java
```
Map<String, String> errors = new LinkedHashMap<>();
```
```
e.getBindingResult().getFieldErrors()
```
```
.forEach(f -> errors.put(f.getField(), f.getDefaultMessage()));
```
```
problem.setProperty("errors", errors); // an extra field in the JSON
```
```
return problem;
```
```
}
```
// A rule about the current state was broken, or two edits clashed -> 409
```
@ExceptionHandler({IllegalStateException.class,
```
```
ObjectOptimisticLockingFailureException.class})
```
```
ProblemDetail conflict(RuntimeException e) {
```
```
return ProblemDetail.forStatusAndDetail(HttpStatus.CONFLICT, e.getMessage());
```
```
}
```
```
}
```
// The exception itself is tiny:
```
public class NotFoundException extends RuntimeException {
```
```
public NotFoundException(String message) { super(message); }
```
```
}
```
Now the service just throws, and stays free of anything HTTP
```
Customer customer = customers.findById(request.customerId())
```
```
.orElseThrow(() -> new NotFoundException(
```
```
"Customer " + request.customerId() + " not found"));
```
The real responses
```
Create an order ( POST /api/orders with {"customerId":1,"amount":320.50} ):
```
201 Location: /api/orders/9
```
{"id":9,"customerName":"Asha","status":"PLACED","amount":320.50,
```
```
"createdAt":"2026-11-22T19:48:39.587435046Z"}
```
```
Send a bad body ( {"amount":0} ):
```
400
```
{"type":"about:blank","title":"Bad Request","status":400,
```
"detail":"Some fields are invalid","instance":"/api/orders",
```
"errors":{"amount":"amount must be at least 1","customerId":"customerId is required"}}
```
```
Ask for an order that does not exist ( GET /api/orders/999 ):
```
404
```
{"type":"about:blank","title":"Not Found","status":404,
```
```
"detail":"Order 999 not found","instance":"/api/orders/999"}
```
Pay order 5, then pay it again:
140Beyond Core Java
```
200 {"id":5,"customerName":"Ravi","status":"PAID","amount":320.00, ...}
```
```
409 {"type":"about:blank","title":"Conflict","status":409,
```
"detail":"Only a PLACED order can be paid, this one is PAID",
```
"instance":"/api/orders/5/pay"}
```
Four different situations, one error shape, and the controller contains no try / catch at all.
🤔 PAU S E A N D P R E D I C T
An unexpected NullPointerException is thrown in the service. The advice class above has no
handler for it. What does the client receive?
✅ A N S W E R
A 500 Internal Server Error in Spring Boot's default error format. That is correct: it is a bug on the server,
not the caller's fault. What you must make sure of is that the stack trace is logged on the server and not
sent to the client, which Spring Boot does by default. Many teams add a catch-all
```
@ExceptionHandler(Exception.class) that logs the error and returns a generic 500 Problem Detail.
```
Pagination
Pageable as a controller parameter makes Spring read page , size and sort from the query string. A
repository method that returns Page<T> runs the query for one page plus a count.
```
GET /api/orders?customerId=1&page=0&size=2&sort=createdAt,desc returned (trimmed):
```
```
{
```
"content": [
```
{"id":9,"customerName":"Asha","status":"PLACED","amount":320.50, "...": "..."},
```
```
{"id":3,"customerName":"Asha","status":"CANCELLED","amount":180.00, "...": "..."}
```
],
"totalElements": 4,
"totalPages": 2,
"number": 0,
"size": 2,
"first": true,
"last": false
```
}
```
FIELD MEANING
content The items on this page
totalElements How many items exist in total
totalPages How many pages at this size
number This page's index, starting from 0
141Beyond Core Java
🔬 G O I N G D E E P E R Offset pagination gets slow on deep pages
```
page=5000&size=20 makes the database produce and throw away 100,000 rows to reach the ones
```
```
you want. For very large lists, keyset (cursor) pagination is used instead: "give me 20 orders older
```
than the last one I saw", which becomes where created_at < ? order by created_at desc limit
20 and can use an index directly. You do not need it for small tables, and it is worth knowing it
exists.
The service behind it
@Service
```
public class OrderService {
```
```
private final OrderRepository orders;
```
```
private final CustomerRepository customers;
```
```
private final ApplicationEventPublisher events;
```
```
public OrderService(OrderRepository orders, CustomerRepository customers,
```
```
ApplicationEventPublisher events) {
```
```
this.orders = orders; this.customers = customers; this.events = events;
```
```
}
```
@Transactional // one transaction for the whole method
```
public OrderResponse place(CreateOrderRequest request) {
```
```
Customer customer = customers.findById(request.customerId())
```
```
.orElseThrow(() -> new NotFoundException(
```
```
"Customer " + request.customerId() + " not found"));
```
```
Order order = orders.save(new Order(customer, request.amount()));
```
```
events.publishEvent(new OrderPlacedEvent(order.getId(), customer.getPhone()));
```
```
return OrderResponse.from(order); // entity -> DTO before leaving the service
```
```
}
```
```
@Transactional(readOnly = true)
```
```
public OrderResponse get(Long id) {
```
```
return orders.findById(id).map(OrderResponse::from)
```
```
.orElseThrow(() -> new NotFoundException("Order " + id + " not found"));
```
```
}
```
```
}
```
Notice the service returns a DTO, not an entity. Chapter 17 explains why converting inside the
transaction matters. @Transactional and the event get full chapters of their own.
Testing an endpoint by hand
curl -i -u asha:pass123 -H "Content-Type: application/json" \
```
-d '{"customerId":1,"amount":320.50}' http://localhost:8080/api/orders
```
-i shows the status and headers, -u sends HTTP Basic credentials, -H adds a header, -d sends a
```
body (and makes it a POST ).
```
142Beyond Core Java
Practice
1 What is wrong with this controller method?
```
@GetMapping("/api/orders/cancel/{id}")
```
```
public String cancel(@PathVariable Long id) {
```
```
orderRepository.deleteById(id);
```
```
return "cancelled";
```
```
}
```
2 A DTO field has @NotBlank but empty names are still being saved. What is the first thing to check?
```
3 Which status should each return: (a) created a customer, (b) deleted one successfully, (c) request
```
```
body is not valid JSON, (d) updating a record whose @Version no longer matches?
```
4 Why is it risky to use the JPA entity as the @RequestBody type?
5 Where should the check "does this customer exist?" live: the DTO, the controller or the service?
Interview questions
Q What is the difference between Controller and RestController?
@RestController is @Controller plus @ResponseBody on every method, so return values are written
to the response body, normally as JSON. A plain @Controller method returns a view name unless
annotated with @ResponseBody .
Q What is the difference between PathVariable and RequestParam?
@PathVariable binds a segment of the URL path, used to identify a resource: /orders/9 .
@RequestParam binds a query-string parameter, used for filtering, sorting and paging: ?status=PAID .
Q What does RequestBody do?
It tells Spring to deserialise the HTTP request body, usually JSON, into the parameter's type using a
message converter such as Jackson.
Q How do you handle exceptions globally in Spring Boot?
With a class annotated @RestControllerAdvice containing @ExceptionHandler methods. Each maps
an exception type to a response, so controllers and services do not need try-catch blocks and all
errors share one format.
Q How does validation work in Spring Boot?
Constraint annotations such as @NotNull and @Size are placed on the DTO's fields, and the
controller parameter is annotated with @Valid . If validation fails Spring throws
MethodArgumentNotValidException , which by default becomes a 400 and can be customised in a
controller advice.
Q What is a DTO and why use one?
An object that carries data across a boundary, here the API. It decouples the public contract from the
database model, prevents clients from setting internal fields, avoids leaking internal data and avoids
lazy-loading problems during serialisation.
143Beyond Core Java
Q What is ResponseEntity used for?
To control the full HTTP response: status code, headers and body. For example returning 201 with a
Location header after a create.
Q How do you implement pagination?
Accept a Pageable in the controller, pass it to a Spring Data repository method that returns Page<T> ,
and return the page. The client supplies page , size and sort .
Cheat sheet · Spring REST
```
Layers: Controller HTTP  Service (logic, transaction) → Repository (data).
```
```
@RestController + @RequestMapping("/api/x") . @GetMapping , @PostMapping , ...
```
```
@PathVariable (path), @RequestParam (query), @RequestBody JSON, @RequestHeader .
```
DTOs in and out. Never expose entities.
@Valid on the parameter, constraints on the DTO. No @Valid = no validation.
```
@RestControllerAdvice + @ExceptionHandler → one error shape ( ProblemDetail ).
```
```
Create → ResponseEntity.created(location).body(dto)  201.
```
Lists → Pageable in, Page<Dto> out.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Name the three layers and one thing that must not be in each
Write a POST endpoint with a validated request record from memory
Write an exception handler that returns a 404 Problem Detail
Explain over-posting
Explain what @Valid does and what happens without it
144Beyond Core Java
C H A P T E R 1 7 zqzq17_jpaqzqz
Hibernate and JPA
Hibernate lets you work with objects while it writes the SQL. It saves a huge
amount of typing, and it has four behaviours that surprise everyone once. Meet
them here instead of in production.
Part 5 · Spring ⏱ 3.5 hours
I N T H I S C H A P T E R
What problem is this solving?
Your Java code thinks in objects: an Order has a Customer . Your database thinks in tables: an orders
row has a customer_id number.
With plain JDBC you translate between the two by hand, for every query: write SQL, read each column
out of the ResultSet , call each setter. It is repetitive and easy to get wrong.
```
An ORM (object-relational mapper) does the translation for you.
```
NAME WHAT IT IS
```
JPA The specification: a standard set of annotations and interfaces ( @Entity , EntityManager ).
```
Lives in jakarta.persistence .
Hibernate The most popular implementation of JPA. It does the real work.
Spring Data
JPA
```
A layer on top that writes your repositories for you (next chapter)
```
Your code
objects ➜
Spring Data
JPA ➜
Hibernate
objects ⇄ SQL ➜ JDBC ➜ PostgreSQL
💡 K E Y I D E A The honest deal
Hibernate does not remove the need to know SQL. It writes the SQL, and you remain responsible
for what it writes. Almost every Hibernate performance problem is "it ran different SQL than I
imagined". This chapter is mostly about making the imagined and the real match.
What problem is this solving?
Mapping a class to a table
The persistence context: Hibernate's memory
Lazy loading
Optimistic locking with Version
Cascade and orphan removal, briefly
Choosing an ID strategy
Practice
Interview questions
145Beyond Core Java
Mapping a class to a table
R E V I S I O N C A R D Two entities and their relationship
@Entity // "objects of this class are rows in a table"
```
@Table(name = "customers") // which table (default would be the class name)
```
```
public class Customer {
```
@Id // the primary key
```
@GeneratedValue(strategy = GenerationType.IDENTITY) // the DB generates it (bigserial)
```
```
private Long id;
```
```
@Column(nullable = false)
```
```
private String name;
```
```
@Column(nullable = false, unique = true)
```
```
private String phone;
```
```
@Column(nullable = false)
```
```
private String city;
```
```
protected Customer() {} // JPA REQUIRES a no-argument constructor.
```
// "protected" keeps your own code from using it.
```
public Customer(String name, String phone, String city) {
```
```
this.name = name; this.phone = phone; this.city = city;
```
```
}
```
// Behaviour with a meaningful name, not a bare setter.
```
public void moveTo(String newCity) { this.city = newCity; }
```
// getters ...
```
}
```
@Entity
```
@Table(name = "orders")
```
```
public class Order {
```
```
@Id @GeneratedValue(strategy = GenerationType.IDENTITY)
```
```
private Long id;
```
// MANY orders belong to ONE customer. This side holds the foreign key.
```
@ManyToOne(fetch = FetchType.LAZY, optional = false)
```
```
@JoinColumn(name = "customer_id") // the FK column in "orders"
```
```
private Customer customer;
```
```
@Enumerated(EnumType.STRING) // store "PAID", not the number 1
```
```
@Column(nullable = false)
```
```
private OrderStatus status;
```
```
@Column(nullable = false)
```
```
private BigDecimal amount; // numeric(10,2) <-> BigDecimal
```
```
@Column(name = "created_at", nullable = false)
```
```
private Instant createdAt; // timestamptz <-> Instant
```
```
@Version // optimistic locking (chapter 10), handled for you
```
```
private long version;
```
```
protected Order() {}
```
146Beyond Core Java
```
public Order(Customer customer, BigDecimal amount) {
```
```
this.customer = customer; this.amount = amount;
```
```
this.status = OrderStatus.PLACED; this.createdAt = Instant.now();
```
```
}
```
// The rule lives WITH the data it protects.
```
public void markPaid() {
```
```
if (status != OrderStatus.PLACED)
```
```
throw new IllegalStateException(
```
```
"Only a PLACED order can be paid, this one is " + status);
```
```
status = OrderStatus.PAID;
```
```
}
```
// getters ...
```
}
```
Three details in that card that matter in real projects:
⚠ WATC H O U T EnumType.ORDINAL is a time bomb
By default JPA stores an enum as its position number: PLACED 0, PAID 1, DELIVERED 2. Add a
new value in the middle, or reorder them, and every existing row silently means something else.
```
Always write @Enumerated(EnumType.STRING) .
```
💡 K E Y I D E A Why entities are not records
A record is immutable and has no no-argument constructor. Hibernate needs to create an empty
object and fill it in, and to track changes to it. So entities are normal classes. Use records for DTOs,
as in the last chapter.
💡 K E Y I D E A Rules inside the entity
```
markPaid() refuses an illegal change. If the entity only had setStatus(...) , every caller would
```
have to remember the rule, and one would forget. Putting the rule in the entity means it cannot be
skipped. An entity with behaviour like this is sometimes called a "rich domain model".
Relationships
ANNOTATION MEANING FOREIGN KEY LIVES IN DEFAULT FETCH
@ManyToOne Many orders → one
customer
This table
```
( orders.customer_id )
```
```
EAGER (change it
```
to LAZY
```
@OneToMany(mappedBy =
```
```
"customer")
```
One customer →
many orders
The other table LAZY
@OneToOne One-to-one Either EAGER
@ManyToMany Many-to-many A join table LAZY
The side with the foreign key column is the owning side. mappedBy on the other side means "I am just a
mirror of that field over there".
147Beyond Core Java
You do not need both directions. Start with only @ManyToOne . Add the @OneToMany list only if you really
navigate from customer to orders in code, because a collection that can grow to thousands is
dangerous to load by accident.
The persistence context: Hibernate's memory
This is the concept that explains almost everything else in this chapter.
🎬 P I C T U R E T H I S The shopkeeper's notebook
A shopkeeper serving one customer keeps a small notebook for that visit. Each item fetched from
the back room is noted. If the customer asks for the same item again, the shopkeeper reads the
```
notebook and does not walk to the back room twice. Changes ("make that two kilos") are scribbled
```
in the notebook. When the visit ends, everything in the notebook is entered into the main ledger in
one go, and the page is torn out.
The notebook is the persistence context. A visit is a transaction.
Within one transaction, Hibernate keeps a map of every entity it has loaded, keyed by type and id. That
gives you three behaviours.
1. The first-level cache
Load Customer 1 twice in the same transaction and only one SQL query runs. The second call is
answered from the notebook, and you get the very same Java object.
2. Dirty checking: updates without calling save
🤔 PAU S E A N D P R E D I C T
This service method loads a customer and changes a field. It never calls save . Is the database
updated?
@Transactional
```
public void moveCity(Long customerId, String city) {
```
```
Customer c = customers.findById(customerId).orElseThrow();
```
```
c.moveTo(city); // no save() call
```
```
}
```
✅ A N S W E R
```
Yes. Run on the lab app with moveCity(1, "Ujjain") , then read the customer back:
```
```
city after moveCity without save(): Ujjain
```
When the transaction commits, Hibernate compares every loaded entity with the snapshot it took at load
time. Anything that changed gets an UPDATE . This is dirty checking. A loaded entity inside a transaction
is "live": change it, and the change is saved.
148Beyond Core Java
⚠ WATC H O U T Dirty checking cuts both ways
It is convenient, and it means an accidental change to a managed entity is also saved. If you
modify an entity just to format it for display, inside a transaction, you have written to the database.
Convert to a DTO for display. Never mutate entities for presentation.
3. Entity states
STATE MEANING EXAMPLE
```
Transient A plain new object. Hibernate does not know it. new Customer(...) before saving
```
Managed Tracked by the persistence context. Changes are
saved automatically.
Just loaded or saved, inside a transaction
Detached Was managed, but its transaction has ended.
Changes are not tracked.
An entity returned out of a @Transactional
method
```
Removed Scheduled for deletion at commit After repository.delete(entity)
```
Transient
new ➜
Managed
save / find ➜
Detached
transaction ends
When does the SQL actually run?
Not when you call save . Hibernate collects changes and sends them at flush time: just before commit,
or just before a query that needs up-to-date data. This is why an exception such as a constraint
violation can appear a few lines after the save that caused it.
Lazy loading
```
@ManyToOne(fetch = LAZY) means: when you load an Order , do not load its Customer yet. Put a
```
```
placeholder (a proxy) there, and fetch the real customer only if someone calls a method on it.
```
```
Why: an eager Customer might eagerly load an Address , which loads a City , which loads... Loading
```
one order would drag half the database into memory. Lazy is the right default for every relationship.
It comes with two famous problems.
Problem 1 LazyInitializationException
Load an order in one place, and touch its customer after the transaction has ended:
```
Order o = orders.findById(1L).orElseThrow(); // transaction opens and closes here
```
```
o.getCustomer().getName(); // the notebook is already gone
```
Real output:
```
LazyInitializationException: Could not initialize proxy
```
[com.tiffinbox.domain.Customer#1] - no session
"No session" means the persistence context is closed. The proxy has no way to go and fetch its data.
149Beyond Core Java
💡 K E Y I D E A The clean fix
Finish everything that needs the data inside the transaction, and return a DTO. That is why
```
OrderResponse.from(order) is called inside the @Transactional service method in the last chapter:
```
the customer's name is read while the notebook is still open, and what leaves the method is a plain
record with no proxies in it.
🔬 G O I N G D E E P E R About spring.jpa.open-in-view
Spring Boot has a setting, on by default, that keeps the persistence context open for the whole
web request so lazy loading "just works" in controllers. It hides the exception, and it also hides
extra queries and holds a database connection for the entire request, including while the JSON is
being written. Many teams set spring.jpa.open-in-view=false and convert to DTOs in the service,
which is the approach in this book.
Problem 2 the N1 query problem
This is the most common performance bug in applications that use an ORM. Learn to smell it.
"List delivered orders with each customer's name":
```
List<Order> list = orders.findByStatus(OrderStatus.DELIVERED); // 1 query
```
```
for (Order o : list) {
```
```
names.add(o.getCustomer().getName()); // 1 more query PER customer
```
```
}
```
Hibernate runs 1 query for the orders, then 1 more for each different customer it has to load. With N
customers, that is N1 queries.
Measured on the lab app, using Hibernate's own statistics. There are 6 delivered orders belonging to 4
different customers.
```
orders = 6, names = Asha Asha Ravi Meera Kabir Kabir
```
```
lazy loading: SQL statements = 5 (1 for orders + 4 for customers)
```
Five and not seven, because Asha and Kabir each appear twice and the first-level cache answered the
```
repeat.)
```
Five queries sounds harmless. Now imagine a page of 500 orders: 501 round trips, each a few
milliseconds. That is a two-second page caused by three innocent-looking lines.
Fixing N1
Tell Hibernate up front that you will need the customers, so it fetches them in the same query with a
SQL join.
R E V I S I O N C A R D Two ways to fetch what you need in one query
```
public interface OrderRepository extends JpaRepository<Order, Long> {
```
// The N+1 version: customers are loaded later, one by one.
```
List<Order> findByStatus(OrderStatus status);
```
150Beyond Core Java
// FIX 1: JPQL with JOIN FETCH. "Load orders AND their customer together."
```
@Query("select o from Order o join fetch o.customer where o.status = :status")
```
```
List<Order> findWithCustomerByStatus(@Param("status") OrderStatus status);
```
// FIX 2: an entity graph on a derived query. Same effect, no JPQL.
```
@EntityGraph(attributePaths = "customer")
```
```
List<Order> findByAmountGreaterThan(BigDecimal amount);
```
```
}
```
```
Measured:
```
lazy loading: SQL statements = 5
join fetch: SQL statements = 1
entity graph: SQL statements = 1
✍ YO U R T U R N Turn on SQL logging and count
Add this to application.yml while developing:
logging.level.org.hibernate.SQL: debug
Open any page of your app and watch the console. If you see the same select ... where id = ?
repeated many times with different ids, you have found an N1.
FIX USE WHEN
join fetch / @EntityGraph You need the related entity for every row
A DTO projection query that selects only the columns
you need
Read-only lists and reports. Often the fastest option.
Batch fetching
```
( hibernate.default_batch_fetch_size )
```
Many lazy associations loaded here and there. Turns N
```
queries into a few IN (...) queries.
```
Optimistic locking with @Version
Chapter 10 showed the SQL update ... where id = ? and version = ? . With JPA you write none of it.
Add one field:
@Version
```
private long version;
```
Hibernate now adds and version = ? to every update of that entity, increments the version, and throws
if no row was updated.
```
Run on the lab app: load order 5 twice (two separate copies), mark the first as paid and save, then
```
cancel the second and save.
151Beyond Core Java
first save ok, version now 1
second save: ObjectOptimisticLockingFailureException
status in db: PAID
The second, stale write was refused, and the first change survived. Map that exception to 409 Conflict
in your controller advice, as the previous chapter did.
Cascade and orphan removal, briefly
```
@OneToMany(mappedBy = "order", cascade = CascadeType.ALL, orphanRemoval = true)
```
```
private List<OrderItem> items = new ArrayList<>();
```
```
cascade : when I save or delete the parent, do the same to these children.
```
```
orphanRemoval : if a child is removed from this list, delete it from the database.
```
```
Use them only for true parent-child ownership, where the child has no life of its own (an order and its
```
```
line items). Never cascade from an order to its customer: deleting an order would delete the customer.
```
Choosing an ID strategy
STRATEGY HOW THE ID IS PRODUCED NOTE
IDENTITY The database generates it on
```
insert ( bigserial )
```
Simple. Hibernate must run each insert immediately to learn
the id, which prevents batching inserts.
SEQUENCE Hibernate asks a database
sequence for ids in blocks
Allows batched inserts. Preferred for heavy insert
workloads on PostgreSQL.
UUID Generated in the application No database round trip, ids are unguessable
For learning and for ordinary apps, IDENTITY is fine.
Practice
```
1 Inside a @Transactional method you call findById(7) three times. How many SELECT statements
```
run?
2 A controller receives a list of 200 orders from a service and for each one calls
```
order.getCustomer().getCity() while building the response. open-in-view is false. What
```
happens? And if it were true?
```
3 An enum Status { NEW, PAID, SHIPPED } is stored with the default mapping. Someone adds
```
CANCELLED between NEW and PAID . What breaks?
152Beyond Core Java
4 This method is supposed to give a 10% discount. Why does nothing change in the database?
```
public void discount(Long id) {
```
```
Order o = orders.findById(id).orElseThrow();
```
```
o.applyDiscount(10);
```
```
}
```
5 You see this in the SQL log 300 times in a row, with different ids: select ... from customers where
```
id = ? . What is it and how do you fix it?
```
Interview questions
Q What is the difference between JPA and Hibernate?
JPA is a specification: a standard API and set of annotations for object-relational mapping. Hibernate
is an implementation of that specification, with extra features of its own.
Q What is the persistence context?
The set of entity instances Hibernate is managing in the current transaction. It acts as a first-level
cache, guarantees one object per database row, and tracks changes so they can be written at flush
time.
Q What is dirty checking?
At flush, Hibernate compares each managed entity with the snapshot taken when it was loaded and
issues UPDATE statements for those that changed. So modifying a managed entity inside a
transaction is saved without an explicit save call.
Q What are the entity states?
```
Transient: new, not known to Hibernate. Managed: associated with a persistence context and tracked.
```
```
Detached: previously managed, but the context is closed. Removed: scheduled for deletion.
```
Q What is the difference between lazy and eager fetching?
Eager loads the association together with the owner. Lazy loads it only when first accessed, through
a proxy. Lazy avoids loading unneeded data and is the recommended default, but accessing it
outside a transaction causes LazyInitializationException .
Q What is the N1 problem and how do you solve it?
Loading N parent rows with one query and then issuing one extra query per row to load a lazy
association. It is solved by fetching the association in the original query with JOIN FETCH or an entity
graph, by a DTO projection, or by batch fetching.
Q What causes LazyInitializationException?
Accessing a lazy association or collection after the persistence context that loaded the entity has
been closed. Fix it by loading what is needed inside the transaction, typically with a fetch join, and
returning DTOs.
153Beyond Core Java
Q How does Version work?
It marks a field used for optimistic locking. Every update includes where version = ? and increments
the value. If another transaction changed the row first, zero rows match and an optimistic locking
exception is thrown.
Q What is the difference between save, persist and merge?
persist makes a new transient entity managed. merge copies the state of a detached entity onto a
managed one and returns that managed instance. Spring Data's save calls persist for new entities
and merge for existing ones.
Q Why should ManyToOne be LAZY?
Its default is EAGER, which loads the parent for every row whether needed or not and can chain into
further eager loads. Declaring it LAZY and fetching explicitly when needed keeps queries predictable.
Cheat sheet · JPA and Hibernate
@Entity , @Id , @GeneratedValue . Protected no-arg constructor. Entities are not records.
```
@Enumerated(EnumType.STRING) . Always.
```
```
@ManyToOne(fetch = LAZY) + @JoinColumn . This side owns the foreign key.
```
Persistence context  Hibernate's notebook per transaction: first-level cache + change tracking.
Dirty checking: a managed entity that changes is saved at commit. No save needed.
Managed inside the transaction. Detached after it: changes are ignored.
```
LazyInitializationException = touched a lazy field after the transaction. Build DTOs inside it.
```
N1  1 query for the list  1 per row. Fix: join fetch , @EntityGraph , projection.
@Version = optimistic locking for free → ObjectOptimisticLockingFailureException  409.
Turn on org.hibernate.SQL logging and read what really runs.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Explain the persistence context with the notebook picture
Predict whether an entity change will be saved, given whether the method is transactional
Explain N1 and write a join fetch query to fix it
Explain LazyInitializationException and the DTO fix
Say why EnumType.ORDINAL is dangerous
154Beyond Core Java
C H A P T E R 1 8 zqzq18_spring_dataqzqz
Spring Data JPA and JdbcTemplate
Write an interface, get a working repository. And for the queries that an ORM
handles badly, drop down to plain SQL without leaving Spring.
Part 5 · Spring ⏱ 2.5 hours
I N T H I S C H A P T E R
Repositories you do not have to write
With plain JPA you would write a class per entity with save , findById , delete and so on, each a few
lines of boilerplate around the EntityManager .
With Spring Data JPA you declare an interface, and Spring generates the implementation at startup.
```
public interface CustomerRepository extends JpaRepository<Customer, Long> {
```
```
} // └ entity └ type of its id
```
That empty interface already gives you:
METHOD DOES
```
save(entity) Insert a new one, or update an existing one
```
```
findById(id) Returns Optional<Customer>
```
```
findAll() / findAll(Pageable) All rows, or one page of them
```
```
existsById(id) / count() A boolean / the number of rows
```
```
deleteById(id) / delete(entity) Delete
```
```
saveAll(list) / findAllById(ids) Batch versions
```
```
⚠ WATC H O U T findAll() on a big table
```
```
findAll() loads every row into memory as entities. On a table with lakhs of rows it will run your
```
application out of memory. Use the Pageable version, or a query with a WHERE .
Repositories you do not have to write
Derived queries: the method name is the query
Query: writing it yourself
Locking from a repository
```
Projections: load only what you need
```
```
JdbcTemplate: plain SQL, minus the ceremony
```
JPA or JdbcTemplate?
Practice
Interview questions
155Beyond Core Java
Derived queries: the method name is the query
Spring Data reads the name of your method and builds the query from it.
R E V I S I O N C A R D Derived query methods
```
public interface CustomerRepository extends JpaRepository<Customer, Long> {
```
// select ... from customers where phone = ?
```
Optional<Customer> findByPhone(String phone);
```
// select ... where city = ? order by name asc
```
List<Customer> findByCityOrderByNameAsc(String city);
```
```
// select count(*) > 0 ... where phone = ? (cheaper than loading the row)
```
```
boolean existsByPhone(String phone);
```
```
}
```
```
public interface OrderRepository extends JpaRepository<Order, Long> {
```
```
List<Order> findByStatus(OrderStatus status);
```
// Navigate into a relationship: order.customer.id
```
Page<Order> findByCustomerId(Long customerId, Pageable pageable);
```
```
List<Order> findByAmountGreaterThan(BigDecimal amount);
```
// Several conditions and a limit:
```
List<Order> findTop10ByStatusAndCreatedAtBeforeOrderByCreatedAtAsc(
```
```
OrderStatus status, Instant before);
```
```
}
```
Real results from the lab data:
```
findByCityOrderByNameAsc("Indore") -> [Asha, Meera, Zoya]
```
```
findByPhone("9000000002") -> Ravi
```
The vocabulary:
KEYWORD IN THE NAME SQL
findBy , countBy , existsBy , deleteBy What kind of operation
And , Or Combine conditions
GreaterThan , LessThan , Between , Before , After Comparisons
Like , Containing , StartingWith , IgnoreCase Text matching
In , IsNull , IsNotNull , Not Sets and nulls
OrderBy...Asc / Desc Sorting
Top10 , First Limit
156Beyond Core Java
💡 K E Y I D E A Typos are caught at startup
Spring parses these names when the application starts. If you write findByCitty and there is no
citty property, the app fails to start with a clear message. That is much better than failing at
runtime in front of a user.
⚠ WATC H O U T When the name gets silly, stop
findTop10ByStatusAndCreatedAtBeforeAndAmountGreaterThanOrderByCreatedAtAsc is unreadable.
Once a derived name has more than two conditions, switch to @Query and give the method a name
that says what it is for.
@Query: writing it yourself
JPQL queries over entities
JPQL looks like SQL, but you write class and field names, not table and column names.
// "Order" is the entity class, "o.customer" is the Java field. Not the table.
```
@Query("select o from Order o join fetch o.customer where o.status = :status")
```
```
List<Order> findWithCustomerByStatus(@Param("status") OrderStatus status);
```
:status is a named parameter, bound safely like a ? in a PreparedStatement . Never build JPQL by
concatenating strings.
Native SQL when you need the real thing
Some things JPQL cannot express: window functions, ON CONFLICT , FOR UPDATE SKIP LOCKED ,
PostgreSQL-specific functions. Use nativeQuery = true and write real SQL.
```
@Query(value = """
```
```
select coalesce(sum(amount), 0) from orders
```
where customer_id = :customerId and status = 'DELIVERED'
```
""", nativeQuery = true)
```
```
BigDecimal totalDelivered(@Param("customerId") Long customerId);
```
```
// totalDelivered(1) = 650.00 on the lab data
```
Updates and deletes in bulk
To change many rows without loading them, write an update query and mark it @Modifying .
@Modifying // "this query changes data"
```
@Query("""
```
update Order o set o.status = :to
where o.status = :from and o.createdAt < :before
```
""")
```
```
int moveOld(@Param("from") OrderStatus from,
```
```
@Param("to") OrderStatus to,
```
```
@Param("before") Instant before); // returns rows affected
```
```
// moveOld(PLACED, CANCELLED, now) updated 1 row on the lab data
```
157Beyond Core Java
⚠ WATC H O U T Bulk updates bypass the persistence context
A @Modifying query goes straight to the database. Entities already loaded in the current
persistence context are not refreshed and still show the old values. It also skips @Version checks.
```
Either run it before loading those entities, or use @Modifying(clearAutomatically = true) . And it
```
must be called inside a transaction.
Locking from a repository
Chapter 10's two locking styles, in Spring Data form.
```
Optimistic: the @Version field on the entity. Nothing to write in the repository.
```
```
Pessimistic: ask for a row lock when loading.
```
```
@Lock(LockModeType.PESSIMISTIC_WRITE) // adds FOR UPDATE to the generated SQL
```
```
@Query("select o from Order o where o.id = :id")
```
```
Optional<Order> findByIdForUpdate(@Param("id") Long id);
```
Call it inside a @Transactional method. The lock is held until that transaction ends.
The job-queue claim, as a repository method
Here is the claim query from chapter 10, living in a Spring Data repository as native SQL.
R E V I S I O N C A R D SKIP LOCKED in a repository
```
public interface JobQueueRepository extends JpaRepository<Job, Long> {
```
```
@Query(value = """
```
update jobs
set status = 'RUNNING',
```
locked_by = :worker,
```
```
locked_until = now() + interval '30 seconds',
```
```
attempts = attempts + 1
```
```
where id in (
```
select id from jobs
```
where (status = 'PENDING' and run_at <= now())
```
```
or (status = 'RUNNING' and locked_until < now())
```
order by run_at, id
```
limit :batch
```
```
for update skip locked)
```
returning *
```
""", nativeQuery = true)
```
```
List<Job> claim(@Param("worker") String worker, @Param("batch") int batch);
```
```
}
```
Tested for real: 20 pending jobs, four threads released at the same instant by a latch, each claiming 5.
worker-1 claimed [16, 17, 18, 19, 20]
worker-2 claimed [11, 12, 13, 14, 15]
worker-3 claimed [6, 7, 8, 9, 10]
worker-4 claimed [1, 2, 3, 4, 5]
claimed in total = 20, distinct = 20
158Beyond Core Java
Twenty claimed, twenty distinct. No job was taken twice. This is the kind of test you want in a project
that claims to be safe under concurrency: it does not argue that the code is correct, it shows it.
```
Projections: load only what you need
```
Loading whole entities for a list screen is wasteful when you show three columns. A projection selects
just those columns, straight into a record.
```
public record OrderSummary(Long id, String customerName, BigDecimal amount) {}
```
```
// "select new <full class name>(...)" builds the record directly from the query.
```
```
@Query("""
```
```
select new com.tiffinbox.web.OrderSummary(o.id, c.name, o.amount)
```
from Order o join o.customer c
where o.status = :status
```
""")
```
```
List<OrderSummary> summaries(@Param("status") OrderStatus status);
```
One query, no entities, no persistence-context bookkeeping, no lazy-loading risk. For read-only
screens and reports this is often the best choice.
```
JdbcTemplate: plain SQL, minus the ceremony
```
Remember the JDBC chapter: open connection, prepare, set parameters, loop over the result set, close
everything, handle exceptions. JdbcTemplate does all of that around your SQL.
Spring Boot creates a JdbcTemplate bean automatically. Inject it like anything else.
R E V I S I O N C A R D JdbcTemplate
@Repository
```
public class ReportDao {
```
```
public record CityRevenue(String city, long orders, BigDecimal revenue) {}
```
```
private final JdbcTemplate jdbc;
```
```
public ReportDao(JdbcTemplate jdbc) { this.jdbc = jdbc; }
```
// Many rows -> a List. You supply the SQL and how to turn ONE row into an object.
```
public List<CityRevenue> revenueByCity(BigDecimal minimum) {
```
```
return jdbc.query("""
```
```
select c.city, count(*) as orders, sum(o.amount) as revenue
```
from orders o join customers c on c.id = o.customer_id
where o.status = 'DELIVERED'
group by c.city
```
having sum(o.amount) > ?
```
order by revenue desc
""",
```
(rs, rowNum) -> new CityRevenue( // the "row mapper"
```
```
rs.getString("city"),
```
```
rs.getLong("orders"),
```
```
rs.getBigDecimal("revenue")),
```
```
minimum); // value for the ?
```
```
}
```
159Beyond Core Java
// One value.
```
public int countOrders(long customerId) {
```
```
return jdbc.queryForObject(
```
```
"select count(*) from orders where customer_id = ?",
```
```
Integer.class, customerId);
```
```
}
```
// INSERT / UPDATE / DELETE. Returns rows affected.
```
public int cancel(long orderId) {
```
```
return jdbc.update(
```
"update orders set status = 'CANCELLED' where id = ? and status = 'PLACED'",
```
orderId);
```
```
}
```
```
}
```
Real output:
```
revenueByCity(500) -> [CityRevenue[city=Bhopal, orders=1, revenue=900.00],
```
CityRevenue[city=Pune, orders=2, revenue=800.00],
CityRevenue[city=Indore, orders=3, revenue=770.00]]
```
countOrders(1) -> 3
```
JdbcTemplate takes part in Spring transactions exactly like JPA does. Inside a @Transactional method
both use the same connection and commit together.
JPA or JdbcTemplate?
USE JPA WHEN USE JDBCTEMPLATE / NATIVE SQL WHEN
Loading an entity, changing it, saving it Reports with GROUP BY , window functions
Normal create, read, update, delete Bulk inserts and updates of many rows
You want @Version , dirty checking, relationships ON CONFLICT , SKIP LOCKED , INSERT ... SELECT
You need exact control of the SQL
📌 R E M E M B E R
They are not rivals. Real projects use JPA for everyday entity work and plain SQL for the queries
that matter most for performance. Knowing when to switch is a sign of experience.
Practice
1 Write the derived method name for: all orders of a given status, newest first, at most 5.
```
2 What is wrong with this JPQL? @Query("select o from orders o where o.customer_id = :id")
```
3 A method marked @Modifying with an update query throws TransactionRequiredException . Why?
```
4 A service loads an Order (status PLACED, then calls a @Modifying bulk query that sets all
```
```
PLACED orders to CANCELLED, then prints order.getStatus() . What is printed, and why?
```
160Beyond Core Java
5 You need a report: total revenue per city per month with a running total. JPA entity query, or SQL?
Why?
Interview questions
Q What is Spring Data JPA?
A Spring module that generates repository implementations from interfaces. It provides CRUD
methods, derives queries from method names, supports custom JPQL and native queries, paging and
sorting, on top of JPA and Hibernate.
Q What is the difference between CrudRepository and JpaRepository?
CrudRepository offers basic create, read, update and delete. JpaRepository extends it with paging
and sorting, batch operations and JPA-specific methods such as flush and saveAndFlush .
Q How do derived query methods work?
Spring Data parses the method name at startup: a subject such as findBy , followed by property
names and keywords such as And , GreaterThan and OrderBy . It builds the query from that and fails
startup if a property does not exist.
Q What is the difference between JPQL and native SQL?
JPQL is written against entity classes and fields and is portable across databases. Native SQL is
written against tables and columns and can use database-specific features. Use JPQL by default and
native queries when a feature such as window functions or SKIP LOCKED is needed.
Q What does Modifying do?
It marks a @Query as an update or delete statement instead of a select. The query runs directly
against the database, returns the number of affected rows, bypasses the persistence context and
requires a transaction.
Q How do you apply a pessimistic lock with Spring Data?
```
Annotate a repository query method with @Lock(LockModeType.PESSIMISTIC_WRITE) and call it in a
```
transaction. Hibernate adds FOR UPDATE and the row stays locked until the transaction ends.
Q When would you use JdbcTemplate in a JPA project?
For reporting queries, bulk operations and database-specific SQL where mapping to entities gives no
benefit or where precise control over the statement is needed. It shares the same transaction as JPA.
Q What is a projection?
A query that returns only selected columns, mapped to an interface or a record, instead of full
entities. It reduces the data loaded and avoids persistence-context overhead for read-only use.
161Beyond Core Java
Cheat sheet · Spring Data and JdbcTemplate
interface XRepository extends JpaRepository<X, Long>  CRUD for free.
```
Derived: findByStatusAndCreatedAtBefore , existsByPhone , findTop5By...OrderBy...Desc .
```
```
@Query("JPQL with :params") uses entity names. nativeQuery = true uses table names.
```
@Modifying for bulk update/delete. Needs a transaction. Skips the persistence context.
```
@Lock(PESSIMISTIC_WRITE) = FOR UPDATE . @Version = optimistic.
```
@EntityGraph / join fetch to avoid N1.
```
Projection: select new pkg.Record(...) for read-only lists.
```
```
JdbcTemplate : query(sql, rowMapper, args) , queryForObject , update .
```
```
Never findAll() on a large table.
```
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Write three derived query method names and say what SQL each produces
Explain JPQL versus native queries with one example of each
Write a JdbcTemplate query with a row mapper from memory
Say when you would choose SQL over JPA
162Beyond Core Java
C H A P T E R 1 9 zqzq19_spring_txqzqz
Spring transactions, properly
One annotation, Transactional, replaces twenty lines of JDBC. It also has five
rules that nobody tells you, and each one has caused real money to go missing.
Part 5 · Spring ⏱ 4 hours
I N T H I S C H A P T E R
What @Transactional really does
Recall the manual JDBC transaction from chapter 11
```
con.setAutoCommit(false);
```
```
try {
```
// ... your work ...
```
con.commit();
```
```
} catch (Exception e) {
```
```
con.rollback();
```
```
throw e;
```
```
}
```
@Transactional generates exactly that, around your method.
@Service
```
public class OrderService {
```
@Transactional
```
public OrderResponse place(CreateOrderRequest request) {
```
// everything in here is ONE transaction
```
}
```
```
}
```
How? With the proxy from chapter 15. The receptionist in front of your service does this:
Caller ➜
Proxy
get connection,
BEGIN
➜
Your method
repositories use
that connection
➜
Proxy
COMMIT, or
ROLLBACK on
exception
➜ Caller
What Transactional really does
Rule 1 checked exceptions do not roll back
Rule 2 calling your own method skips the proxy
Rule 3 it must be a public method on a Spring
bean
Rule 4 catching the exception cancels the rollback
Rule 5 keep slow work out of the transaction
Doing something after the commit
```
Propagation: what if a transaction already exists?
```
Read-only transactions
Isolation and timeout
```
TransactionTemplate: explicit, small transactions
```
Async and Scheduled in two minutes
Where should Transactional go?
Practice
Interview questions
163Beyond Core Java
Every repository call and every JdbcTemplate call made inside that method, on that thread, uses the
same connection and therefore the same transaction. They all commit together or roll back together.
💡 K E Y I D E A Hold on to this sentence
@Transactional works only when the call passes through the Spring proxy, and only reacts to
exceptions that leave the method. Four of the five rules below are consequences of that one
sentence.
Everything below was run on the lab application. The outputs are real.
Rule 1: checked exceptions do not roll back
🤔 PAU S E A N D P R E D I C T
Both methods save a customer and then throw. After each call, is the customer in the database?
@Transactional
```
public void saveThenThrowRuntime(String phone) {
```
```
customers.save(new Customer("Temp", phone, "Pune"));
```
```
throw new IllegalStateException("boom (unchecked)");
```
```
}
```
@Transactional
```
public void saveThenThrowChecked(String phone) throws IOException {
```
```
customers.save(new Customer("Temp", phone, "Pune"));
```
```
throw new IOException("boom (checked)");
```
```
}
```
✅ A N S W E R
after RuntimeException: saved? false <- rolled back, as expected
after checked IOException: saved? true <- COMMITTED. Nothing was undone.
```
By default Spring rolls back only for unchecked exceptions ( RuntimeException and Error ). A checked
```
exception is treated as a "normal" outcome, and the transaction commits.
The fix is one attribute:
```
@Transactional(rollbackFor = Exception.class)
```
```
public void saveThenThrowCheckedWithRollbackFor(String phone) throws IOException { ... }
```
with rollbackFor = Exception.class: saved? false
164Beyond Core Java
⚠ WATC H O U T Why this bites
Imagine a method that debits an account, then calls a file or network API that throws IOException .
The debit is committed, the credit never happens, and the caller gets an exception that looks like
```
"it failed". Either make your business exceptions extend RuntimeException (the common choice),
```
or set rollbackFor .
Rule 2: calling your own method skips the proxy
This is the most famous Spring bug. It is the receptionist problem.
@Service
```
public class TxDemoService {
```
```
// NOT transactional. It calls inner() on "this".
```
```
public boolean outerCallsInner(String phone) {
```
```
return inner(phone); // same as this.inner(phone)
```
```
}
```
@Transactional
```
public boolean inner(String phone) {
```
```
customers.save(new Customer("Temp", phone, "Pune"));
```
// Ask Spring: is a real transaction active right now?
```
return TransactionSynchronizationManager.isActualTransactionActive();
```
```
}
```
```
}
```
Real output:
```
inner() called from another bean (through the proxy): transaction active = true
```
```
inner() called via this.inner() from the same class: transaction active = false
```
Same method, same annotation. Called from inside its own class, the annotation did nothing.
```
Controller ➜ Proxy ➜ outerCallsInner()on the real object ➜
```
```
this.inner()
```
direct call, proxy never
sees it
The outside call entered through the proxy, but outerCallsInner is not transactional, so the proxy
```
started nothing. Then this.inner() is a plain Java call on the real object. The receptionist is at the
```
front desk and has no idea it happened.
```
What it costs: if inner() did two writes and the second failed, the first would stay, because each save
```
ran in its own little transaction.
Three fixes
FIX WHEN
Put @Transactional on the outer method that is
called from outside
Usually the right answer. The transaction should cover
the whole use case anyway.
165Beyond Core Java
FIX WHEN
```
Move inner() to another bean and inject it When the inner part really needs its own transaction
```
settings
Use TransactionTemplate for an explicit block When only part of a method should be transactional
```
(shown below)
```
📌 R E M E M B E R
@Transactional on a method only matters when that method is called from another bean.
Rule 3: it must be a public method on a Spring bean
The proxy can only intercept what it can override and what Spring manages.
SITUATION TRANSACTIONAL?
public method on a @Service , called from another bean Yes
private method No. A proxy cannot intercept it. Silently ignored.
```
Object you created with new MyService() No. Spring never wrapped it.
```
final method or final class No. The generated subclass cannot override it.
```
Called via this.method() No (rule 2
```
"Silently ignored" is the dangerous part. There is no error and no warning. The code runs, without a
transaction.
Rule 4: catching the exception cancels the rollback
The proxy rolls back when an exception leaves the method. If you catch it inside, the proxy sees a
normal return and commits.
@Transactional
```
public void transfer() {
```
```
debit();
```
```
try {
```
```
credit(); // throws
```
```
} catch (Exception e) {
```
```
log.error("credit failed", e); // swallowed. Method returns normally...
```
```
}
```
```
} // ...so Spring COMMITS the debit.
```
If you must catch, either rethrow, or tell Spring explicitly:
```
TransactionAspectSupport.currentTransactionStatus().setRollbackOnly();
```
166Beyond Core Java
🔬 G O I N G D E E P E R The opposite surprise: UnexpectedRollbackException
A transactional method A calls transactional method B on another bean. B throws a
RuntimeException . A catches it and carries on happily. At the end, A's commit fails with
UnexpectedRollbackException .
```
Why: both shared one transaction. When the exception passed through B's proxy, the shared
```
transaction was marked rollback-only. A swallowing the exception cannot un-mark it. When A's
proxy tries to commit, Spring refuses and tells you so. A transaction cannot be half rolled back.
Rule 5: keep slow work out of the transaction
A transaction holds a database connection and row locks from start to finish. Look at this innocent
```
method:
```
@Transactional
```
public void placeAndNotify(Order order) {
```
```
orders.save(order);
```
```
smsClient.send(order.phone(), "Order placed"); // an HTTP call: 200 ms to 30 s
```
```
}
```
While the SMS provider takes its time, a connection from your pool of 10 is stuck. Ten slow SMS calls
and the eleventh request cannot get a connection at all. And there is a second bug hiding here: if the
method throws after the SMS was sent, the order is rolled back, and the customer has a message about
an order that does not exist.
The cure for both is the next section.
Doing something after the commit
You often want: save the order, and only if that really committed, send the SMS.
Spring's tool for this is an event plus a listener that waits for the commit.
R E V I S I O N C A R D Publish an event, react after commit
// 1. A plain record describing what happened.
```
public record OrderPlacedEvent(Long orderId, String customerPhone) {}
```
// 2. Publish it INSIDE the transaction. Nothing is sent yet.
@Service
```
public class OrderService {
```
```
private final ApplicationEventPublisher events;
```
// ... constructor ...
@Transactional
```
public OrderResponse place(CreateOrderRequest request) {
```
```
Order order = orders.save(new Order(customer, request.amount()));
```
```
events.publishEvent(new OrderPlacedEvent(order.getId(), customer.getPhone()));
```
```
return OrderResponse.from(order);
```
```
}
```
```
}
```
167Beyond Core Java
// 3. The listener runs ONLY AFTER the transaction has committed.
@Component
```
public class SmsListener {
```
@Async // on another thread, so the request does not wait
@TransactionalEventListener // default phase = AFTER_COMMIT
```
public void onOrderPlaced(OrderPlacedEvent event) {
```
```
try {
```
```
smsClient.send(event.customerPhone(), "Order " + event.orderId() + " placed");
```
```
} catch (RuntimeException e) {
```
// The order IS saved. A failed SMS must not break anything else.
```
log.warn("Could not send SMS for order {}", event.orderId(), e);
```
```
}
```
```
}
```
```
}
```
Tested both ways:
transaction commits: listener ran -> [SMS to 9000000001 for order 9]
```
transaction rolls back: listener ran? -> [] (nothing sent)
```
@EVENTLISTENER @TRANSACTIONALEVENTLISTENER
Runs Immediately, inside the publisher's
transaction
```
After the transaction commits (by default)
```
If the transaction rolls
back
Already ran. The SMS went out. Never runs
Use for Things that must be part of the same
transaction
Side effects: SMS, email, calling other
systems
⚠ WATC H O U T "After commit" is not "guaranteed"
If the server crashes in the instant between the commit and the listener running, the order is saved
and the SMS is never sent. For things that must happen, write a row to a jobs table in the same
transaction as the order, and let a worker send it with retries. That is the job queue from chapter
10, and the pattern has a name: the transactional outbox. An after-commit listener is for things that
are nice to have.
```
Propagation: what if a transaction already exists?
```
```
When transactional method A calls transactional method B (on another bean), should B join A's
```
transaction or start its own? That choice is called propagation.
PROPAGATION BEHAVIOUR USE FOR
REQUIRED
```
(default)
```
Join the current one. If none, start one. Almost everything
REQUIRES_NEW Always start a new, separate transaction. The
outer one is paused.
Things that must be saved even if
the caller fails
168Beyond Core Java
PROPAGATION BEHAVIOUR USE FOR
MANDATORY Must already be in a transaction, or throw Methods that must never run on
their own
SUPPORTS Join if one exists, otherwise run without Rare
NOT_SUPPORTED Pause any transaction and run without one Slow, non-database work
NEVER Throw if a transaction exists Rare
NESTED A savepoint inside the current transaction Partial rollback
REQUIRES_NEW in action
"Record every registration attempt in an audit log, even if the registration itself fails."
@Service
```
public class AuditService {
```
```
@Transactional(propagation = Propagation.REQUIRES_NEW) // its own transaction
```
```
public void record(String message) {
```
```
jdbc.update("insert into audit_log (message) values (?)", message);
```
```
}
```
```
}
```
@Service
```
public class TxDemoService {
```
@Transactional
```
public void placeWithAudit(String phone) {
```
```
audit.record("someone tried to register " + phone); // commits on its own
```
```
customers.save(new Customer("Temp", phone, "Pune"));
```
```
throw new IllegalStateException("registration failed"); // outer rolls back
```
```
}
```
```
}
```
Real result:
outer failed: registration failed
customer saved? false <- the outer transaction rolled back
audit rows: 1 <- the REQUIRES_NEW transaction had already committed
⚠ WATC H O U T REQUIRES_NEW needs a second connection
The outer transaction keeps its connection while the inner one takes another. Under load, every
request needs two connections at once, and a pool that would have been fine can deadlock on
itself. Use REQUIRES_NEW sparingly and never in a loop.
```
Note that AuditService is a separate bean. Putting record() in the same class and calling it with
```
```
this.record() would hit rule 2, and it would quietly join the outer transaction.
```
169Beyond Core Java
Read-only transactions
```
@Transactional(readOnly = true)
```
```
public OrderResponse get(Long id) { ... }
```
```
readOnly = true is a hint that this method only reads. Hibernate then skips dirty checking (no
```
snapshots, less memory and CPU, and the driver or database may optimise. A common convention:
@Service
```
@Transactional(readOnly = true) // default for every method in the class
```
```
public class OrderService {
```
```
public OrderResponse get(Long id) { ... } // read-only
```
@Transactional // overrides for writes
```
public OrderResponse place(CreateOrderRequest r) { ... }
```
```
}
```
Isolation and timeout
```
@Transactional(isolation = Isolation.REPEATABLE_READ, timeout = 5)
```
isolation sets the level from chapter 9 for this transaction. The default is the database's default
```
(read committed in PostgreSQL.
```
```
timeout (seconds) rolls the transaction back if it runs too long.
```
Remember from chapter 9 at REPEATABLE_READ or SERIALIZABLE , the database may reject your
transaction with a serialization failure, and you must retry it. The retry must wrap the whole
transactional method from outside. A retry loop inside the method would be retrying within the same
doomed transaction.
```
TransactionTemplate: explicit, small transactions
```
Sometimes an annotation is the wrong shape. A worker needs: a short transaction to claim work, no
transaction during the slow part, and another short one to record the result. TransactionTemplate lets
you draw those boundaries by hand.
R E V I S I O N C A R D A worker with three phases
@Component
```
public class JobWorker {
```
```
private final JobQueueRepository jobs;
```
```
private final JdbcTemplate jdbc;
```
```
private final TransactionTemplate tx; // Spring Boot provides this bean
```
```
public JobWorker(JobQueueRepository jobs, JdbcTemplate jdbc, TransactionTemplate tx) {
```
```
this.jobs = jobs; this.jdbc = jdbc; this.tx = tx;
```
```
}
```
170Beyond Core Java
```
@Scheduled(fixedDelay = 500) // 500 ms after the previous run FINISHED
```
```
public void poll() {
```
// PHASE 1: claim in a short transaction. Committed when the lambda returns.
```
List<Job> claimed = tx.execute(status -> jobs.claim("worker-1", 10));
```
```
for (Job job : claimed) {
```
// PHASE 2: the slow work. NO transaction, NO connection held.
```
boolean ok = doSlowWork(job); // HTTP call, SMS, etc.
```
// PHASE 3: record the outcome in another short transaction.
```
// "and locked_by = ?" : only if the job is still ours (lease not lost).
```
```
tx.executeWithoutResult(status -> jdbc.update(
```
"update jobs set status = ?, locked_until = null "
- "where id = ? and locked_by = ?",
```
ok ? "DONE" : "PENDING", job.getId(), "worker-1"));
```
```
}
```
```
}
```
```
}
```
This is the "claim, work, record" shape from chapter 10, and it sidesteps rule 2 completely, because no
annotation on a self-called method is involved.
@Async and @Scheduled in two minutes
Both need switching on once:
@Configuration
@EnableAsync
@EnableScheduling
```
public class SchedulingConfig {}
```
ANNOTATION EFFECT
@Async on a method The call returns immediately. The method runs on another thread.
```
@Scheduled(fixedDelay = 500) Run again 500 ms after the previous run ends. Runs never overlap.
```
```
@Scheduled(fixedRate = 500) Start a run every 500 ms, regardless of how long each takes
```
```
@Scheduled(cron = "0 0 2 * * *") At 0200 every day
```
⚠ WATC H O U T Two traps
 @Async is also proxy-based. Rule 2 applies: calling an @Async method through this runs it
synchronously.
 A transaction is tied to a thread. An @Async method runs on a different thread, so it does not
share the caller's transaction. It needs its own.
171Beyond Core Java
⚠ WATC H O U T Scheduled with several servers
If you run three copies of your application, a @Scheduled job runs on all three. For "send the daily
```
report once", that means three reports. Solutions: a lock in the database (the ShedLock library is
```
```
the usual choice), or design the job so several instances can run safely, which is exactly what SKIP
```
LOCKED gives you.
Where should @Transactional go?
```
On the service layer: the public method that represents one complete use case ("place an order",
```
```
"transfer money").
```
PLACE VERDICT
Service
methods
Yes. One business operation, one transaction.
Controllers No. The transaction would stay open while the response is written, and HTTP concerns do
not belong inside it.
Repositories Spring Data repositories are already transactional per call. Do not rely on that for multi-step
```
work: each call would be its own transaction.
```
Practice
1 A method annotated @Transactional saves an order, then throws a custom
PaymentFailedException extends Exception . Is the order saved?
2 Find the bug:
@Service
```
public class ImportService {
```
```
public void importAll(List<Row> rows) {
```
```
for (Row r : rows) importOne(r);
```
```
}
```
@Transactional
```
public void importOne(Row r) {
```
```
repoA.save(r.a());
```
```
repoB.save(r.b());
```
```
}
```
```
}
```
3 An order is saved and an SMS is sent inside one @Transactional method. The SMS provider is
slow. Name two separate problems.
```
4 @Transactional private void updateStock() is called from a public method of the same class.
```
How many reasons are there for it not to be transactional?
```
5 Method A  @Transactional ) calls B on another bean. B is @Transactional(propagation =
```
```
REQUIRES_NEW) and inserts an audit row. A then throws a RuntimeException . What is in the
```
database?
172Beyond Core Java
```
6 A service method is @Transactional and wraps its whole body in try { ... } catch (Exception
```
```
e) { log.error(...); } . A repository call inside throws. Is the transaction rolled back?
```
Interview questions
Q How does Transactional work internally?
Spring wraps the bean in a proxy. When a transactional method is called through the proxy, an
interceptor obtains a connection, begins a transaction and binds it to the current thread. After the
method returns it commits. If a qualifying exception propagates out, it rolls back.
Q What is the self-invocation problem?
When a method calls another method of the same class, the call goes directly to the target object and
not through the Spring proxy, so annotations such as @Transactional , @Async or @Cacheable on the
second method have no effect. The fix is to call it from another bean, put the annotation on the entry
method, or use TransactionTemplate .
Q For which exceptions does Spring roll back by default?
For unchecked exceptions, meaning RuntimeException and Error . Checked exceptions cause a
commit unless rollbackFor is specified.
Q What is transaction propagation? Explain REQUIRED and REQUIRES_NEW.
It defines how a transactional method behaves when a transaction already exists. REQUIRED , the
default, joins the existing transaction or starts one. REQUIRES_NEW suspends the existing one and runs
in a new independent transaction that commits or rolls back on its own.
Q What does readOnly = true do?
It marks the transaction as read-only. Hibernate skips dirty checking and flushing, which saves work,
and the database or driver may apply optimisations. It documents intent and prevents accidental
writes through JPA.
Q Why should you not make HTTP calls inside a transaction?
The transaction holds a pooled connection and row locks while it waits for the remote call. A slow
remote service then exhausts the pool and blocks other transactions. Also, the remote side effect
cannot be rolled back if the transaction later fails.
Q What is the difference between EventListener and TransactionalEventListener?
@EventListener runs synchronously when the event is published, inside the publisher's transaction.
@TransactionalEventListener defers the listener to a transaction phase, by default after commit, so it
runs only if the transaction succeeds.
Q Does Transactional work on private methods?
No. Proxies can only intercept public methods invoked from outside the bean. On a private method
the annotation is ignored without any error.
173Beyond Core Java
Q What is the transactional outbox pattern?
Instead of calling an external system directly, the service writes a message row to an outbox table in
the same database transaction as the business change. A separate worker reads the outbox and
delivers the messages with retries. This guarantees that the business change and the intent to notify
are saved atomically.
Q What happens if an inner transactional method throws and the outer one catches it?
With REQUIRED both share one transaction, which is marked rollback-only when the exception passes
the inner proxy. The outer method continues, but on commit Spring throws
UnexpectedRollbackException and everything is rolled back.
Cheat sheet · Spring transactions
@Transactional = begin / commit / rollback around the method, done by a proxy.
Works only for public methods on Spring beans, called from another bean.
```
this.method() → proxy bypassed → no transaction.
```
```
Rolls back on RuntimeException and Error . Not on checked exceptions ( rollbackFor ).
```
Catching the exception inside → it commits.
```
REQUIRED joins. REQUIRES_NEW is independent (and needs a second connection).
```
```
readOnly = true for queries.
```
No slow or external calls inside a transaction.
```
Side effects: @TransactionalEventListener (after commit), or a jobs/outbox table for guarantees.
```
Precise boundaries: TransactionTemplate .
Put it on service methods.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Explain how the proxy makes @Transactional work
List the five rules from memory
Predict commit or rollback for a checked versus an unchecked exception
Explain the self-invocation bug with the receptionist picture
Explain why an SMS should go in an after-commit listener or a jobs table
174Beyond Core Java
C H A P T E R 2 0 zqzq20_securityqzqz
Spring Security
Who are you, and what are you allowed to do? Two questions, a chain of filters,
and a short list of mistakes that end up in the news.
Part 5 · Spring ⏱ 3 hours
I N T H I S C H A P T E R
Two questions
🎬 P I C T U R E T H I S The office building
At the gate, a guard checks your ID card. That is authentication: are you who you say you are?
Inside, your card opens the canteen and your own floor, but not the server room. That is
```
authorization: now that we know who you are, are you allowed in here?
```
They are different checks, done at different moments, and they fail with different status codes.
AUTHENTICATION AUTHORIZATION
Question Who are you? What may you do?
Proof Password, token, API key Roles, ownership
Failure 401 Unauthorized 403 Forbidden
Short name AuthN AuthZ
How Spring Security sits in front of your app
Remember filters from chapter 14 checkpoints every request passes through. Spring Security is a
chain of filters placed before your controllers.
Two questions
How Spring Security sits in front of your app
A complete configuration
HTTP Basic, and why it needs HTTPS
Storing passwords
Loading users from your database
Who is calling? Reading the current user
The check everyone forgets: ownership
Roles and method-level rules
A custom filter: API keys
CSRF, and why the example disables it
Sessions versus tokens, and JWT in one page
Slowing down attackers
Practice
Interview questions
175Beyond Core Java
Request ➜ Security filterswho is this? ➜ Authorization checkare they allowed? ➜ Your controller
If a filter says no, the request never reaches your code.
The moment you add spring-boot-starter-security to a project, every endpoint is locked and a
random password is printed in the console. That is deliberate: secure by default. You then open things
up on purpose.
A complete configuration
Everything in this chapter was run on the lab application.
R E V I S I O N C A R D SecurityFilterChain
@Configuration
```
public class SecurityConfig {
```
@Bean
```
SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
```
http
// Our API is called by apps with a header, not by browser forms.
```
// (CSRF is explained later in this chapter.)
```
```
.csrf(csrf -> csrf.disable())
```
// Do not create HTTP sessions. Every request must carry credentials.
```
.sessionManagement(s -> s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
```
// RULES ARE CHECKED TOP TO BOTTOM. FIRST MATCH WINS.
```
.authorizeHttpRequests(auth -> auth
```
```
.requestMatchers("/api/public/**").permitAll() // anyone
```
```
.requestMatchers("/api/admin/**").hasRole("ADMIN") // admins only
```
```
.requestMatchers("/api/hooks/**").hasRole("HOOK") // machine callers
```
```
.anyRequest().authenticated()) // the rest: logged in
```
// Accept "Authorization: Basic ..." credentials.
```
.httpBasic(Customizer.withDefaults())
```
```
// Our own filter, placed early in the chain (shown below).
```
```
.addFilterBefore(new ApiKeyFilter("demo-key-123"),
```
```
UsernamePasswordAuthenticationFilter.class);
```
```
return http.build();
```
```
}
```
@Bean
```
PasswordEncoder passwordEncoder() {
```
```
return new BCryptPasswordEncoder();
```
```
}
```
// Where users come from. In-memory here to keep the example small.
@Bean
```
UserDetailsService users(PasswordEncoder encoder) {
```
```
return new InMemoryUserDetailsManager(
```
```
User.withUsername("asha")
```
```
.password(encoder.encode("pass123")).roles("USER").build(),
```
```
User.withUsername("admin")
```
```
.password(encoder.encode("admin123")).roles("ADMIN").build());
```
176Beyond Core Java
```
}
```
```
}
```
Real results:
GET /api/orders/1 no credentials -> 401
GET /api/orders/1 asha, wrong password -> 401
GET /api/public/delivery-info no credentials -> 200
```
GET /api/admin/stats asha (role USER) -> 403
```
```
GET /api/admin/stats admin (role ADMIN) -> 200
```
⚠ WATC H O U T Order of rules matters
```
The rules are tried from top to bottom and the first match wins. If .anyRequest().authenticated()
```
were written first, it would match everything and the lines below would never be reached. Put
specific paths first and the catch-all last.
💡 K E Y I D E A Deny by default
```
The last line, .anyRequest().authenticated() , means a new endpoint you add next month is
```
protected automatically. The opposite style, listing what to protect and leaving the rest open,
means one forgotten line exposes data. Always finish with a catch-all that denies.
HTTP Basic, and why it needs HTTPS
With Basic authentication, the client sends the username and password on every request, in one
```
header:
```
```
Authorization: Basic YXNoYTpwYXNzMTIz
```
That odd string is just asha:pass123 in Base64. Base64 is an encoding, not encryption. Anyone can
reverse it in one second.
So Basic auth is only acceptable over HTTPS, where the whole request is encrypted in transit. It is fine
for demos, internal tools and server-to-server calls. For a public app with many users you would use
```
tokens (see JWT below).
```
When credentials are missing, the server replies 401 with a header telling the client how to authenticate.
From the lab app:
WWW-Authenticate: Basic realm="Realm"
177Beyond Core Java
Storing passwords
⚠ WATC H O U T Never store a password as it is
If your users table holds pass123 in plain text, one leaked database backup hands an attacker
every customer's password. And because people reuse passwords, also their email and bank
logins.
You store a hash: the output of a one-way function. You can turn a password into a hash, and you
cannot turn the hash back.
At login, you hash what the user typed and compare the two hashes.
But not just any hash. Fast hashes such as MD5 or SHA256 let an attacker try billions of guesses per
second. Password hashes are built to be slow on purpose. The usual choice is BCrypt.
Two real BCrypt hashes of the same password, pass123 :
$2a$10$gbShKmIPQwDDU209Tm5BrORu4qv2qdVRzoi1y1.ES3o7jTUV5WB96
$2a$10$KpKxJpCuyZ9E8/EZkmtXpu4b7VUmMSrDeX56vDQEr2J85.v5LCpE.
```
They are different. Yet matches("pass123", hash) returned true for both, and false for a wrong
```
password.
PART OF THE HASH MEANING
$2a$ The BCrypt version
10 The cost 2¹⁰ rounds. Each 1 doubles the work.
Next 22 characters A random salt, different for every password
The rest The hash itself
The salt is why the same password gives different hashes. An attacker cannot precompute a table of
common passwords, and two users with the same password do not look the same.
The cost makes each check slow. One check took about 60 ms on the test machine. You do not
notice that at login. An attacker trying a billion guesses notices a great deal.
```
String hash = encoder.encode(rawPassword); // when the user registers
```
```
boolean ok = encoder.matches(rawPassword, hash); // when the user logs in
```
📌 R E M E M B E R
```
Hash passwords with BCrypt (or Argon2. Never MD5, never SHA256 alone, never plain text, and
```
never write your own.
Loading users from your database
Replace the in-memory users with a bean that loads from your table.
178Beyond Core Java
@Service
```
public class DatabaseUserDetailsService implements UserDetailsService {
```
```
private final AppUserRepository users;
```
```
public DatabaseUserDetailsService(AppUserRepository users) { this.users = users; }
```
@Override
```
public UserDetails loadUserByUsername(String username) {
```
```
AppUser u = users.findByUsername(username)
```
```
.orElseThrow(() -> new UsernameNotFoundException(username));
```
```
return User.withUsername(u.getUsername())
```
```
.password(u.getPasswordHash()) // the stored BCrypt hash
```
```
.roles(u.getRole()) // "USER" -> authority "ROLE_USER"
```
```
.build();
```
```
}
```
```
}
```
Spring Security calls this during login, then uses your PasswordEncoder to compare the typed password
with the stored hash.
Who is calling? Reading the current user
After authentication, Spring stores the user in the security context for the duration of the request. You
can ask for it in a controller method:
```
@GetMapping("/api/me/orders")
```
```
public List<OrderResponse> myOrders(Authentication authentication) {
```
```
String username = authentication.getName(); // "asha"
```
```
return orders.listForUser(username);
```
```
}
```
The check everyone forgets: ownership
Look again at an endpoint from earlier:
```
@GetMapping("/api/orders/{id}")
```
```
public OrderResponse get(@PathVariable Long id) { return orders.get(id); }
```
It requires a login. Good. But which logged-in user? Asha logs in and requests /api/orders/4 , which is
Ravi's order. The code checks that she is authenticated, loads order 4 and returns it.
⚠ WATC H O U T The most common real-world API vulnerability
Authentication proved who Asha is. Nothing checked that order 4 is hers. By changing the number
```
in the URL she can read every customer's orders. This is called IDOR (insecure direct object
```
```
reference) or broken object-level authorization, and it tops security risk lists for APIs year after
```
year.
The fix is to make ownership part of the query, so another user's row is simply never found:
179Beyond Core Java
// Repository
```
Optional<Order> findByIdAndCustomerUsername(Long id, String username);
```
// Service
```
public OrderResponse get(Long id, String username) {
```
```
return orders.findByIdAndCustomerUsername(id, username)
```
```
.map(OrderResponse::from)
```
```
.orElseThrow(() -> new NotFoundException("Order " + id + " not found"));
```
```
}
```
💡 K E Y I D E A 404 or 403 for someone else's data?
Returning 404 is usually better. A 403 confirms "order 4 exists, you just cannot see it", which leaks
information. A 404 says nothing.
Roles and method-level rules
URL rules in the filter chain are coarse. For finer control, put the rule on the method.
@Configuration
@EnableMethodSecurity // switch it on once
```
class MethodSecurityConfig {}
```
@Service
```
public class RefundService {
```
```
@PreAuthorize("hasRole('ADMIN')") // checked before the method runs
```
```
public void refund(Long orderId) { ... }
```
```
@PreAuthorize("#username == authentication.name") // only for your own data
```
```
public Profile profile(String username) { ... }
```
```
}
```
@PreAuthorize is implemented with a proxy. So everything from chapter 19's rule 2 applies: a call
through this skips the check.
```
hasRole("ADMIN") looks for an authority called ROLE_ADMIN . The ROLE_ prefix is added for you by
```
```
.roles("ADMIN") and by hasRole . Mixing hasRole with an authority stored without the prefix is a
```
classic "why am I getting 403?" problem.
A custom filter: API keys
```
Machine callers (a payment gateway calling your webhook, another internal service) do not have
```
usernames. They send a key in a header.
R E V I S I O N C A R D An API-key filter
```
public class ApiKeyFilter extends OncePerRequestFilter {
```
```
private final String expectedKey;
```
```
public ApiKeyFilter(String expectedKey) { this.expectedKey = expectedKey; }
```
180Beyond Core Java
// Only look at requests under /api/hooks/
@Override
```
protected boolean shouldNotFilter(HttpServletRequest request) {
```
```
return !request.getRequestURI().startsWith("/api/hooks/");
```
```
}
```
@Override
```
protected void doFilterInternal(HttpServletRequest request,
```
HttpServletResponse response,
```
FilterChain chain)
```
```
throws ServletException, IOException {
```
```
String key = request.getHeader("X-API-Key");
```
```
if (expectedKey.equals(key)) {
```
// Tell Spring Security: this request is authenticated as "payment-gateway"
// with the authority ROLE_HOOK.
```
var auth = new UsernamePasswordAuthenticationToken(
```
"payment-gateway", null,
```
List.of(new SimpleGrantedAuthority("ROLE_HOOK")));
```
```
SecurityContextHolder.getContext().setAuthentication(auth);
```
```
}
```
// Always continue. If we did not authenticate, the authorization rules
// further down the chain will reject the request with 401.
```
chain.doFilter(request, response);
```
```
}
```
```
}
```
POST /api/hooks/payment no key -> 401
POST /api/hooks/payment X-API-Key: demo-key-123 -> 200
In a real system the key comes from configuration, is stored hashed, is compared in constant time, and
```
the webhook body is also verified with an HMAC signature (chapter 13.
```
CSRF, and why the example disables it
```
CSRF (cross-site request forgery) is an attack on browser sessions that use cookies.
```
You are logged into your bank in one tab. In another tab, a malicious page silently submits a form to
yourbank.com/transfer . The browser automatically attaches your bank cookie, and the bank thinks
you sent it.
The defence is a secret CSRF token that the real site puts in its own forms and the attacker's page
cannot know.
Now look at our API there is no cookie. The client must add an Authorization header to each request
explicitly. A malicious page cannot make the browser add that header, so there is nothing to forge.
HOW THE CLIENT AUTHENTICATES NEED CSRF PROTECTION?
A session cookie sent automatically by the browser Yes. Keep it enabled.
```
An Authorization header Basic, Bearer token, API key) No. Disabling is standard.
```
181Beyond Core Java
⚠ WATC H O U T Do not disable CSRF by reflex
"I disabled CSRF because the tutorial did" is a poor answer. The correct reasoning is: "this API is
stateless and authenticated by a header, not a cookie, so CSRF does not apply."
Sessions versus tokens, and JWT in one page
```
SESSION TOKEN (FOR EXAMPLE JWT)
```
After login the server gives you A random session id in a cookie A signed token
Where the user's data lives In the server's memory or store Inside the token
Each request Server looks the session up Server just verifies the signature
Scaling to many servers Needs a shared session store Any server can verify
Logging someone out immediately Easy: delete the session Hard: the token is valid until it expires
What a JWT is
A JSON Web Token is three Base64 pieces separated by dots:
eyJhbGciOiJIUzI1NiJ9 <- header
.eyJzdWIiOiJhc2hhIiwicm9sZSI6IlVTRVIiLCJleHAiOjE3OTUwMDM2MDB9 <- payload
.5mhBHq... <- signature
```
Decoded header: {"alg":"HS256"}
```
```
Decoded payload: {"sub":"asha","role":"USER","exp":1795003600}
```
PART CONTAINS
Header The signing algorithm
```
Payload "Claims": who the user is ( sub ), roles, expiry time ( exp )
```
Signature An HMAC or RSA signature over the first two parts, made with the server's secret
It is the webhook signature idea from chapter 13, applied to login. The server signs a small statement
```
("this is asha, role USER, valid until 3 pm"). On later requests it only has to check the signature, with no
```
database lookup.
⚠ WATC H O U T Three things people get wrong about JWT
 It is signed, not encrypted. Anyone can decode the payload and read it. Never put passwords
or secrets in it.
 You cannot easily revoke it. A stolen token works until it expires. So access tokens are short-
```
lived (minutes), paired with a longer-lived refresh token.
```
 Always check the signature and the expiry, and never accept a token whose algorithm is
none .
182Beyond Core Java
You do not need to implement JWT to start working. You do need to be able to explain the table above
and the three warnings. OAuth2 is one level up: a standard for letting a user log in through another
```
provider ("Sign in with Google") or letting one app act on a user's behalf. Know what it is for. You will
```
use a library for it.
Slowing down attackers
A login endpoint with no limit lets an attacker try thousands of passwords a minute. Rate limiting caps
how often something may happen.
ALGORITHM IDEA WEAKNESS
Fixed window "At most 5 attempts per minute", counter
resets each minute
A burst at the edge: 5 at 120059 and 5 more
at 120100
Sliding
window
Count attempts in the last 60 seconds,
measured from now
More bookkeeping
Token bucket A bucket refills at a steady rate. Each
request takes a token.
Allows short bursts by design, which is often
what you want
```
An in-memory limiter (a ConcurrentHashMap of counters) works for one server. With several servers
```
each has its own counts, so the limit is multiplied. Shared limits need a shared store such as Redis.
Practice
1 A request with a valid login gets 403 on /api/admin/reports . The user's authorities contain
```
ADMIN , and the rule is .hasRole("ADMIN") . Why?
```
2 What is wrong with this rule order?
```
.anyRequest().authenticated()
```
```
.requestMatchers("/api/public/**").permitAll()
```
```
3 A users table stores sha256(password) . Give two weaknesses compared with BCrypt.
```
```
4 GET /api/invoices/{id} requires authentication and returns the invoice by id. What is missing?
```
5 A team disables CSRF protection on an app that logs users in with a session cookie and serves
HTML forms. Is that safe?
6 Someone suggests putting the user's password inside the JWT so the server can re-check it. Why
is that a bad idea?
Interview questions
Q What is the difference between authentication and authorization?
Authentication verifies identity: who the caller is. Authorization decides whether that identity may
perform a given action on a given resource. Failed authentication gives 401, failed authorization 403.
183Beyond Core Java
Q How does Spring Security work at a high level?
It installs a chain of servlet filters in front of the application. Filters extract credentials from the
request, authenticate them and store the result in the security context. An authorization step then
checks the request against configured rules before it reaches the controller.
Q How should passwords be stored?
As salted hashes produced by a deliberately slow algorithm such as BCrypt or Argon2. The salt
defeats precomputed tables and hides identical passwords, and the work factor makes brute force
expensive. Plain text or fast hashes must never be used.
Q What is CSRF and when can it be disabled?
An attack in which a malicious site causes a logged-in user's browser to send an unwanted request
that carries the user's cookies. It is prevented with CSRF tokens. It can be disabled for stateless APIs
that authenticate with a header instead of cookies, because the browser does not add such headers
automatically.
Q What is a JWT and what are its parts?
A signed token containing claims. It has a header naming the algorithm, a payload with claims such
as subject, roles and expiry, and a signature over both. The server verifies the signature to trust the
claims without a lookup.
Q What are the drawbacks of JWT?
It cannot be revoked easily before expiry, the payload is readable so it must not contain secrets,
tokens grow as claims are added, and key management matters. Short lifetimes with refresh tokens
are the usual mitigation.
Q What is the difference between hasRole and hasAuthority?
```
hasRole("X") checks for an authority named ROLE_X , adding the prefix automatically.
```
```
hasAuthority("X") checks for exactly X .
```
Q What is IDOR?
Insecure direct object reference: an endpoint that returns or modifies an object identified by a client-
supplied id without checking that the caller is allowed to access that particular object. The fix is to
enforce ownership or permission on every object access.
Q What does SessionCreationPolicy.STATELESS do?
It tells Spring Security never to create or use an HTTP session. Each request must be authenticated
on its own, which suits token- or header-based APIs.
Q Where can you apply authorization rules in Spring Security?
At the URL level in the SecurityFilterChain , and at the method level with annotations such as
@PreAuthorize after enabling method security. Ownership checks are usually done in the service or
query.
184Beyond Core Java
Cheat sheet · Spring Security
AuthN  who 401. AuthZ  allowed? 403.
```
Security = a chain of filters before your controllers.
```
```
SecurityFilterChain : specific matchers first, .anyRequest().authenticated() last.
```
Basic auth  Base64, not encryption. HTTPS only.
```
Passwords: BCrypt. Salted, slow, one-way.
```
```
hasRole("ADMIN") ⇔ authority ROLE_ADMIN .
```
Check ownership, not just login. Query by id AND user. Prefer 404.
CSRF matters for cookie sessions. Header-authenticated stateless APIs may disable it.
JWT signed, not encrypted. Short-lived. Hard to revoke.
@PreAuthorize is proxy-based: self-calls skip it.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Explain authentication versus authorization with the office picture
Write a SecurityFilterChain with public, admin and authenticated rules
Explain why BCrypt hashes of the same password differ
Explain the ownership bug and its fix
Give the correct reason for disabling CSRF on a stateless API
185Beyond Core Java
C H A P T E R 2 1 zqzq21_testingqzqz
Testing Spring applications
A unit test proves your logic. An integration test proves your application. This
chapter is how you test controllers, queries and race conditions for real.
Part 5 · Spring ⏱ 2.5 hours
I N T H I S C H A P T E R
Why unit tests are not enough
Chapter 3 tested a PriceCalculator alone. That catches logic mistakes. It cannot catch any of these:
The SQL in your @Query has a typo
A migration forgot a column the entity needs
@Valid is missing, so validation never runs
The security rules block the wrong URL
Two workers can claim the same job
Each of those lives in the gaps between classes. To test the gaps you start the real application, with a
real database, and send it real requests.
Unit test
one class, mocks, ms ➜
Slice test
one layer, some Spring ➜
Integration test
whole app + real DB
More realistic to the right, slower to the right. You want many on the left and enough on the right.
Why unit tests are not enough
SpringBootTest: start the whole application
```
MockMvc: test the HTTP layer without a network
```
A real database with Testcontainers
Keeping tests independent
Testing concurrency
Slice tests: one layer at a time
What to test, in order of value
Practice
Interview questions
186Beyond Core Java
@SpringBootTest: start the whole application
@SpringBootTest // builds the complete application context
```
class OrderServiceIT {
```
```
@Autowired OrderService orderService; // real beans, wired for real
```
```
@Autowired OrderRepository orders;
```
@Test
```
void placingAnOrderSavesItAsPlaced() {
```
```
OrderResponse created = orderService.place(
```
```
new CreateOrderRequest(1L, new BigDecimal("320.50")));
```
```
Order saved = orders.findById(created.id()).orElseThrow();
```
```
assertThat(saved.getStatus()).isEqualTo(OrderStatus.PLACED);
```
```
}
```
```
}
```
Spring starts once and reuses the same context for every test class with the same configuration, so
```
the start-up cost (a few seconds) is paid once, not per test.
```
```
MockMvc: test the HTTP layer without a network
```
MockMvc sends a fake HTTP request through the real filters, security, controller, validation and
exception handler, and lets you assert on the response. No port is opened.
R E V I S I O N C A R D Controller tests with MockMvc
@SpringBootTest
@AutoConfigureMockMvc // gives us a MockMvc bean
```
class OrderApiIT {
```
```
@Autowired MockMvc mvc;
```
@Test
```
void createsAnOrder() throws Exception {
```
```
mvc.perform(post("/api/orders")
```
```
.with(httpBasic("asha", "pass123")) // credentials
```
```
.contentType(MediaType.APPLICATION_JSON)
```
```
.content("""
```
```
{"customerId": 1, "amount": 320.50}
```
```
"""))
```
```
.andExpect(status().isCreated()) // 201
```
```
.andExpect(header().exists("Location"))
```
```
.andExpect(jsonPath("$.status").value("PLACED")) // look inside the JSON
```
```
.andExpect(jsonPath("$.customerName").value("Asha"));
```
```
}
```
@Test
```
void rejectsAnInvalidBody() throws Exception {
```
```
mvc.perform(post("/api/orders")
```
```
.with(httpBasic("asha", "pass123"))
```
```
.contentType(MediaType.APPLICATION_JSON)
```
```
.content("""
```
```
{"amount": 0}
```
```
"""))
```
187Beyond Core Java
```
.andExpect(status().isBadRequest()) // 400
```
```
.andExpect(jsonPath("$.errors.customerId").value("customerId is required"))
```
```
.andExpect(jsonPath("$.errors.amount").value("amount must be at least 1"));
```
```
}
```
@Test
```
void requiresLogin() throws Exception {
```
```
mvc.perform(get("/api/orders/1"))
```
```
.andExpect(status().isUnauthorized()); // 401
```
```
}
```
@Test
```
void normalUsersCannotOpenAdminPages() throws Exception {
```
```
mvc.perform(get("/api/admin/stats").with(httpBasic("asha", "pass123")))
```
```
.andExpect(status().isForbidden()); // 403
```
```
}
```
```
}
```
jsonPath picks values out of the response: $ is the root, $.errors.amount walks into nested objects,
$.content[0].id reaches into arrays.
💡 K E Y I D E A What this one test class has proven
JSON is parsed into the DTO. @Valid is switched on. The exception handler produces the right
shape. Security rules are in the right order. The service and repository work against a real
database. All the wiring from four chapters, checked in about a second.
A real database with Testcontainers
Your tests need PostgreSQL. Not H2 or another in-memory stand-in.
⚠ WATC H O U T Why not an in-memory database?
H2 is not PostgreSQL. ON CONFLICT , SKIP LOCKED , partial indexes, jsonb , window function details
and locking behaviour all differ or are missing. Tests that pass on H2 can fail in production, and the
features most worth testing are exactly the ones H2 lacks. Test on the database you ship with.
Testcontainers starts a real PostgreSQL in Docker when the tests begin and removes it when they end.
Nothing to install, nothing left behind.
R E V I S I O N C A R D Testcontainers  Spring Boot
// One base class. Every integration test extends it.
@SpringBootTest
@Testcontainers // manage the containers below
```
public abstract class PostgresIntegrationTest {
```
@Container // start before tests, stop after
@ServiceConnection // Spring Boot points the datasource at it
```
static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16");
```
// "static" = ONE container shared by all tests in the class.
// Flyway then runs your real migrations against it at startup.
```
}
```
188Beyond Core Java
<!-- pom.xml, all with <scope>test</scope> -->
<dependency>
<groupId>org.springframework.boot</groupId>
<artifactId>spring-boot-testcontainers</artifactId>
</dependency>
<dependency>
<groupId>org.testcontainers</groupId>
<artifactId>junit-jupiter</artifactId>
</dependency>
<dependency>
<groupId>org.testcontainers</groupId>
<artifactId>postgresql</artifactId>
</dependency>
```
@ServiceConnection Spring Boot 3.1 and later) reads the container's random port and credentials and
```
configures the datasource for you. Docker must be running on the machine that runs the tests.
Keeping tests independent
Chapter 3's rule still holds: each test must be able to run alone and in any order. With a shared database
that takes a little care.
APPROACH HOW TRADE-OFF
Clean before each
test
@BeforeEach runs truncate ... restart
identity cascade and inserts what the test needs
Simple and realistic. Works
with multi-threaded tests.
@Transactional on
the test
Spring rolls the test's transaction back at the end Fast and tidy, but see the
warning
@BeforeEach
```
void cleanDatabase() {
```
```
jdbc.execute("truncate orders, customers, jobs restart identity cascade");
```
```
jdbc.update("insert into customers (name, phone, city) "
```
- "values ('Asha', '9000000001', 'Indore')");
```
}
```
⚠ WATC H O U T Transactional on a test can hide bugs
When the test method is transactional, your whole test runs inside one transaction that is never
committed. That means:
```
Code that only works after a commit never runs: @TransactionalEventListener(AFTER_COMMIT)
```
listeners are not triggered.
Lazy loading always works inside the test, hiding a LazyInitializationException that
production would throw.
Other threads cannot see the test's uncommitted data, so concurrency tests do not work at all.
For anything involving transactions, events or threads, use the truncate approach.
189Beyond Core Java
Testing concurrency
A claim like "two workers never take the same job" deserves a test that actually races threads.
🎬 P I C T U R E T H I S The starting pistol
If you tell four runners "go" one after another, the first has a head start and it is not a race. For a
fair race they all line up, and one pistol shot releases them together.
In Java the pistol is a CountDownLatch . Every thread waits at the latch. You open it once, and they
all run at the same instant, which gives the bug its best chance to appear.
R E V I S I O N C A R D A real race test
@Test
```
void fourWorkersNeverClaimTheSameJob() throws Exception {
```
```
jdbc.update("insert into jobs (type) select 'SEND_SMS' from generate_series(1, 20)");
```
```
ExecutorService pool = Executors.newFixedThreadPool(4);
```
```
CountDownLatch start = new CountDownLatch(1); // the starting pistol
```
```
List<Future<List<Long>>> results = new ArrayList<>();
```
```
for (int w = 1; w <= 4; w++) {
```
```
String worker = "worker-" + w;
```
```
results.add(pool.submit(() -> {
```
```
start.await(); // line up and wait
```
// Each worker claims in its OWN transaction.
```
return tx.execute(status ->
```
```
jobs.claim(worker, 5).stream().map(Job::getId).toList());
```
```
}));
```
```
}
```
```
start.countDown(); // BANG: all four go at once
```
```
List<Long> all = new ArrayList<>();
```
```
for (Future<List<Long>> f : results) all.addAll(f.get());
```
```
pool.shutdown();
```
```
assertThat(all).hasSize(20); // every job was claimed...
```
```
assertThat(new HashSet<>(all)).hasSize(20); // ...and none of them twice
```
```
}
```
Real output from this test on the lab app:
worker-1 claimed [16, 17, 18, 19, 20]
worker-2 claimed [11, 12, 13, 14, 15]
worker-3 claimed [6, 7, 8, 9, 10]
worker-4 claimed [1, 2, 3, 4, 5]
claimed in total = 20, distinct = 20
190Beyond Core Java
✍ YO U R T U R N Make it fail on purpose
Remove for update skip locked from the claim query and run the test again. Watch what happens
to the "distinct" number. A test you have never seen fail is a test you cannot fully trust. Breaking
the code on purpose and seeing the test catch it is the best proof that the test is worth having.
💡 K E Y I D E A A caution about race tests
A passing concurrency test does not prove the absence of a race. It shows the race did not
```
happen this time. Run it many times ( @RepeatedTest(20) ), use more threads than cores, and
```
combine it with reasoning about the locks. A failing one, however, is solid proof of a bug.
Slice tests: one layer at a time
Starting the whole application for every small check is slower than necessary. Spring offers slices that
load only part of it.
ANNOTATION LOADS USE FOR
```
@WebMvcTest(OrderController.class) Only the web layer: that controller,
```
advice, filters, JSON. Services must
be mocked.
Fast tests of request
mapping, validation and
status codes
@DataJpaTest Only JPA entities, repositories,
Flyway
Testing queries
@SpringBootTest Everything End-to-end flows
```
@WebMvcTest(OrderController.class)
```
```
class OrderControllerTest {
```
```
@Autowired MockMvc mvc;
```
```
@MockitoBean OrderService orders; // a Mockito mock placed in the Spring context
```
@Test
@WithMockUser // pretend someone is logged in
```
void returns404WhenTheServiceSaysNotFound() throws Exception {
```
```
when(orders.get(999L)).thenThrow(new NotFoundException("Order 999 not found"));
```
```
mvc.perform(get("/api/orders/999"))
```
```
.andExpect(status().isNotFound())
```
```
.andExpect(jsonPath("$.detail").value("Order 999 not found"));
```
```
}
```
```
}
```
📝 S I D E N OT E A naming change
@MockitoBean replaced the older @MockBean from Spring Boot 3.4 onward. You will see @MockBean
in older projects and tutorials. They do the same job.
191Beyond Core Java
⚠ WATC H O U T DataJpaTest and the in-memory trap
By default @DataJpaTest tries to replace your database with an in-memory one. Add
```
@AutoConfigureTestDatabase(replace = Replace.NONE) (plus your Testcontainers setup) so that
```
queries are tested on real PostgreSQL.
What to test, in order of value
 Business rules in entities and services: plain unit tests. Fast and many.
 Every custom query: at least one test on real PostgreSQL.
 The main API flows MockMvc tests for the happy path and the important failures 400, 401, 403,
404, 409.
 Anything you claim about concurrency or idempotency: a race test.
 The schema: constraints you rely on, tested by trying to break them and expecting the database to
refuse.
📌 R E M E M B E R
Do not chase a coverage percentage. Ask: "if this broke, would a test tell me before a customer
does?"
Practice
1 A team's tests use H2 and all pass. In production a query with ON CONFLICT DO NOTHING fails. What
went wrong in their testing approach?
2 A test class is annotated @Transactional . A test asserts that an email is sent by a
@TransactionalEventListener after an order is placed. It fails: no email. The feature works in
production. Why?
3 In a race test, why use a CountDownLatch instead of simply submitting the tasks to the executor?
4 What does @WebMvcTest not load, and what must you therefore provide?
5 You want to prove that the database refuses two payments with the same idempotency key.
Describe the test.
Interview questions
Q What is the difference between SpringBootTest and WebMvcTest?
@SpringBootTest loads the full application context for integration tests. @WebMvcTest loads only the
MVC layer for the specified controllers, with other beans mocked, so it is faster and focused on web
behaviour.
192Beyond Core Java
Q What is MockMvc?
A test utility that dispatches simulated HTTP requests through the Spring MVC stack, including filters,
security, controllers and exception handlers, without starting a network server, and provides
assertions on the response.
Q What is Testcontainers and why use it?
A library that starts real dependencies such as PostgreSQL in Docker containers for the duration of
tests. It lets integration tests run against the same database engine as production, so engine-specific
SQL and behaviour are actually tested.
Q Why avoid H2 for testing a PostgreSQL application?
The dialects and behaviour differ: upserts, locking clauses, partial indexes, JSON types and isolation
details. Tests may pass on H2 and fail in production, or features cannot be tested at all.
Q How do you keep integration tests isolated?
Reset state before each test, either by truncating tables and reinserting fixtures, or by running each
test in a transaction that is rolled back. The transactional approach is unsuitable when testing
commit-dependent behaviour or multiple threads.
Q How would you test for a race condition?
Start several threads that perform the contended operation, release them simultaneously with a
CountDownLatch , then assert an invariant: no duplicates, a correct final count, or no oversell. Repeat
the test many times to increase confidence.
```
Q What is MockitoBean (or MockBean) for?
```
It replaces a bean in the Spring test context with a Mockito mock, so a slice or integration test can
control the behaviour of a dependency such as an external client.
Q What does DataJpaTest do?
It configures only the JPA components: entities, repositories and the datasource. Each test runs in a
rolled-back transaction. By default it substitutes an embedded database, which should be disabled
when testing against a real one.
Cheat sheet · Testing Spring
@SpringBootTest = whole app. @WebMvcTest = web only. @DataJpaTest  JPA only.
```
MockMvc : perform(post(...).content(...)) then andExpect(status()...) ,
```
```
jsonPath("$.field") .
```
Real PostgreSQL via Testcontainers + @ServiceConnection . Not H2.
Isolate with truncate ... restart identity cascade in @BeforeEach .
@Transactional tests never commit: after-commit listeners and threads will not work.
Race tests: threads + CountDownLatch + assert an invariant. Repeat them.
Break the code on purpose and watch the test fail.
```
@MockitoBean (was @MockBean ) to fake a dependency in the context.
```
193Beyond Core Java
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Write a MockMvc test for a POST that expects 201 and checks a JSON field
Explain why tests should run on real PostgreSQL
Explain what a transactional test can hide
Write the skeleton of a race test with a latch
194Beyond Core Java
C H A P T E R 2 2 zqzq22_batchqzqz
Spring Batch
A file with a lakh of rows arrives every night. It must be processed reliably,
survive bad rows, and never be half done. That is a different kind of
programming from handling a web request.
Part 5 · Spring ⏱ 3 hours
I N T H I S C H A P T E R
A different shape of problem
A web request handles one small thing in milliseconds. A batch job handles a huge pile of things with
nobody waiting on the other end: importing a settlement file, generating invoices at month end,
recalculating a ledger.
🎬 P I C T U R E T H I S The examination hall
A teacher has 1,000 answer sheets to mark. She does not carry all 1,000 home at once, mark them,
and enter the results in one sitting. If she spilled tea on sheet 900, she would lose a day's work.
She takes a bundle of 50. Marks them. Enters those 50 results in the register and signs. Then the
next bundle. If something goes wrong in bundle 7, bundles 1 to 6 are safely recorded, and she
restarts from bundle 7.
That is chunk processing, and it is the heart of Spring Batch.
Naive code for an import looks like this, and has three problems:
```
List<Row> all = readWholeFile(file); // 1. the whole file in memory
```
```
for (Row r : all) save(r); // 2. one giant transaction, or one per row
```
// 3. one bad row kills the entire run
PROBLEM WHAT SPRING BATCH GIVES YOU
Memory Reads a few items at a time, never the whole file
Transactions One transaction per chunk: a middle path between "all" and "each"
A different shape of problem
The vocabulary
How a chunk step runs
A complete job
Fault tolerance: skip and retry
```
Tasklets: steps that are not chunks
```
The job repository: Spring Batch's memory
Passing data in: StepScope
Running jobs in a web application
A performance lesson that goes beyond batch
When not to use Spring Batch
Practice
Interview questions
195Beyond Core Java
PROBLEM WHAT SPRING BATCH GIVES YOU
Bad rows Skip and retry rules
"Where did it stop?" Remembers progress in the database and can restart
"Did it run? How many rows?" Records every run with counts
The vocabulary
Job
the whole task ➜
Step
one phase of it ➜
Chunk
a small group of items ➜
Item
one row
WORD MEANING
Job The whole batch process, for example "import customers"
Step One phase of a job. A job has one or more steps, run in order.
Chunk-oriented step Reads, processes and writes items in groups
Tasklet step Does one thing, such as a single SQL statement or deleting a file
JobParameters The inputs to one run: which file, which date
JobRepository Tables where Spring Batch records every run and its progress
How a chunk step runs
A chunk step has three parts, and the way they are called is the most important thing to understand.
PART CALLED JOB
ItemReader Once per item Return the next item, or null when there are no more
ItemProcessor Once per item Validate or transform it. Return null to drop it.
ItemWriter Once per chunk, with the whole list Save them all
With a chunk size of 3
read 1 ➜ read 2 ➜ read 3 ➜ process 1,2, 3 ➜ write 1, 2,3 ➜ COMMIT
Then the next three. Each chunk is ONE database transaction.
💡 K E Y I D E A Why chunks?
One huge transaction for a lakh of rows holds locks for minutes, and a failure at row 99,999
throws everything away.
One transaction per row means a lakh of commits, which is very slow.
A chunk of 100 to 1,000 is the balance: few commits, and a failure costs you only one chunk.
196Beyond Core Java
A complete job
This job imports customers from a CSV file. It was run for real on the lab application.
The input file:
name,phone,city
Farhan,9111111111,Pune
Gita,9222222222,Indore
BadPhone,12345,Pune <- invalid phone
Hari,9333333333,Bhopal
NoCity,9444444444, <- no city
Asha Again,9000000001,Indore <- this phone already exists in the table
Isha,9555555555,Indore
R E V I S I O N C A R D Reader, processor, writer
```
public record CustomerRow(String name, String phone, String city) {}
```
@Configuration
```
public class ImportCustomersConfig {
```
// ---------- READER: one CSV line -> one CustomerRow ----------
@Bean
@StepScope // created fresh for each run, so it can read that run's parameters
```
FlatFileItemReader<CustomerRow> customerReader(
```
```
@Value("#{jobParameters['file']}") String file) { // which file? from the run
```
```
return new FlatFileItemReaderBuilder<CustomerRow>()
```
```
.name("customerReader")
```
```
.resource(new FileSystemResource(file))
```
```
.linesToSkip(1) // skip the header line
```
```
.delimited().names("name", "phone", "city")
```
```
.targetType(CustomerRow.class) // map columns onto the record
```
```
.build();
```
```
}
```
// ---------- PROCESSOR: validate / transform ONE item ----------
@Bean
```
ItemProcessor<CustomerRow, CustomerRow> customerProcessor() {
```
```
return row -> {
```
```
if (!row.phone().matches("\\d{10}")) {
```
// Throwing = "this row is BAD". The skip rule below decides what happens.
```
throw new InvalidRowException("Bad phone for " + row.name());
```
```
}
```
```
if (row.city().isBlank()) {
```
```
return null; // returning null = FILTER: quietly drop it
```
```
}
```
```
return new CustomerRow(row.name().trim(), row.phone(), row.city().trim());
```
```
};
```
```
}
```
// ---------- WRITER: save a whole CHUNK in one batch ----------
@Bean
```
JdbcBatchItemWriter<CustomerRow> customerWriter(DataSource dataSource) {
```
```
return new JdbcBatchItemWriterBuilder<CustomerRow>()
```
```
.dataSource(dataSource)
```
// ON CONFLICT DO NOTHING makes the write IDEMPOTENT: importing
197Beyond Core Java
// the same file twice does not create duplicates.
```
.sql("insert into customers (name, phone, city) values (?, ?, ?) "
```
- "on conflict (phone) do nothing")
```
.itemPreparedStatementSetter((row, ps) -> {
```
```
ps.setString(1, row.name());
```
```
ps.setString(2, row.phone());
```
```
ps.setString(3, row.city());
```
```
})
```
```
.assertUpdates(false) // a skipped duplicate is not an error
```
```
.build();
```
```
}
```
R E V I S I O N C A R D Step and job
@Bean
```
Step importStep(JobRepository jobRepository,
```
PlatformTransactionManager transactionManager,
FlatFileItemReader<CustomerRow> customerReader,
ItemProcessor<CustomerRow, CustomerRow> customerProcessor,
```
JdbcBatchItemWriter<CustomerRow> customerWriter) {
```
```
return new StepBuilder("importStep", jobRepository)
```
// <input type, output type> chunk size 3 one transaction per chunk
```
.<CustomerRow, CustomerRow>chunk(3, transactionManager)
```
```
.reader(customerReader)
```
```
.processor(customerProcessor)
```
```
.writer(customerWriter)
```
```
.faultTolerant() // switch on skip / retry rules
```
```
.skip(InvalidRowException.class) // a bad row: note it, carry on
```
```
.skipLimit(10) // ...but give up after 10 bad rows
```
```
.build();
```
```
}
```
@Bean
```
Job importCustomersJob(JobRepository jobRepository, Step importStep) {
```
```
return new JobBuilder("importCustomers", jobRepository)
```
```
.start(importStep)
```
```
// .next(anotherStep) more steps run in order
```
```
.build();
```
```
}
```
```
}
```
Launching it:
```
JobParameters params = new JobParametersBuilder()
```
```
.addString("file", "/data/customers.csv")
```
```
.addLong("startedAt", System.currentTimeMillis()) // makes this run unique
```
```
.toJobParameters();
```
```
JobExecution execution = jobLauncher.run(importCustomersJob, params);
```
198Beyond Core Java
What actually happened
job status = COMPLETED
```
read = 7 filtered = 1 written = 5 skipped = 1 commits = 3
```
```
customers in table: 9 (5 before + 4 new)
```
Trace each of the seven lines:
ROW WHAT HAPPENED COUNTED AS
Farhan, Gita, Hari,
Isha
Valid, inserted written
BadPhone Processor threw InvalidRowException skipped
NoCity Processor returned null filtered
Asha Again Passed to the writer. ON CONFLICT DO NOTHING inserted
nothing.
```
written (but no new
```
```
row)
```
🤔 PAU S E A N D P R E D I C T
The report says written = 5 , yet only 4 new customers appeared. Is that a bug?
✅ A N S W E R
No. written counts the items handed to the writer, not the rows the database inserted. "Asha Again"
reached the writer, and the SQL chose to do nothing because the phone already existed. This distinction
matters when you report results to a business user: say "5 rows processed, 4 new customers", and get
the second number from the database.
Filter versus skip
FILTER SKIP
```
How Processor returns null An exception listed in .skip(...)
```
Meaning "Not relevant, ignore it" "This item is broken"
Counted in filterCount skipCount
Has a limit? No Yes, skipLimit . Exceed it and the step fails.
The skip limit is a safety valve. Three bad rows in a lakh is normal. Fifty thousand bad rows means
someone sent the wrong file, and you want the job to stop, not to "succeed" having imported half of
nothing.
Fault tolerance: skip and retry
```
.faultTolerant()
```
```
.skip(InvalidRowException.class).skipLimit(10) // permanently bad: move on
```
```
.retry(TransientDataAccessException.class).retryLimit(3) // temporary trouble: try again
```
199Beyond Core Java
FAILURE TYPE EXAMPLE RIGHT RESPONSE
The data is wrong A malformed phone number Skip. Retrying will fail the same way.
The environment
hiccuped
A database deadlock, a brief network
blip
Retry. It will probably work next
time.
⚠ WATC H O U T A chunk can run more than once
When something in a chunk fails, its transaction is rolled back and Spring Batch processes those
```
items again (to find the bad one, or to retry). So your processor and writer must be safe to run
```
twice for the same item:
The processor should not have side effects such as sending an email.
The writer should be idempotent. That is what ON CONFLICT DO NOTHING buys you here.
```
State kept in memory during a chunk (a "seen ids" set, a running total) must cope with seeing
```
the same item again.
This is the batch version of "at-least-once, so be idempotent" from chapter 10.
```
Tasklets: steps that are not chunks
```
Some steps are a single action: delete a temp file, run one SQL statement.
@Bean
```
Step markInactiveStep(JobRepository jobRepository, PlatformTransactionManager tm,
```
```
JdbcTemplate jdbc) {
```
```
return new StepBuilder("markInactiveStep", jobRepository)
```
```
.tasklet((contribution, chunkContext) -> {
```
// One set-based statement: the database does the work.
```
int rows = jdbc.update("""
```
update customers set active = false
```
where id not in (select customer_id from orders
```
```
where created_at > now() - interval '1 year')
```
```
""");
```
```
contribution.incrementWriteCount(rows);
```
```
return RepeatStatus.FINISHED; // do not call me again
```
```
}, tm)
```
```
.build();
```
```
}
```
💡 K E Y I D E A Let the database do set work
If a step can be written as one SQL statement, do that. Reading a lakh of rows into Java, deciding
something simple, and writing them back one by one is hundreds of times slower than insert ...
select or one update ... where . Reach for a chunk step when each item really needs Java logic
or the data comes from a file.
The job repository: Spring Batch's memory
Spring Batch records everything in its own tables. They were created automatically in the lab database:
200Beyond Core Java
batch_job_instance, batch_job_execution, batch_job_execution_params,
batch_job_execution_context, batch_step_execution, batch_step_execution_context
TABLE REMEMBERS
batch_job_instance "Job X with parameters Y" exists
batch_job_execution Each attempt at running it: start, end, status
batch_step_execution Per step: read, write, skip and commit counts
..._context Saved progress, so a restart knows where to continue
Two consequences:
1. The same job with the same parameters will not run twice. A job name plus its identifying
parameters is one job instance. Once it has completed, launching it again is refused with
JobInstanceAlreadyCompleteException . That protects you from importing the 5 November file twice. It is
also why the example adds a timestamp parameter when it does want a fresh run.
2. A failed job can be restarted. Launch it again with the same parameters and it continues from the
last committed chunk. Bundles 1 to 6 are not redone.
Passing data in: @StepScope
A normal bean is created once at startup, before any job runs, so it cannot know which file today's run
should read. @StepScope delays creating the bean until the step starts, when the job parameters are
available.
@Bean
@StepScope
```
FlatFileItemReader<CustomerRow> customerReader(
```
```
@Value("#{jobParameters['file']}") String file) { ... }
```
Forgetting @StepScope here gives a startup error about jobParameters not being available. It is a rite of
passage.
Running jobs in a web application
```
jobLauncher.run(...) blocks until the job finishes. For a job started by an HTTP request, that would
```
hold the request for minutes.
The usual design:
```
 The request creates a record of the run with status PENDING and returns its id straight away ( 202
```
```
Accepted ).
```
```
 The job runs in the background (an asynchronous job launcher, or a worker picking it up).
```
```
 The client polls GET /api/imports/{id} for the status and counts.
```
Also set spring.batch.job.enabled=false , or Spring Boot will run every job automatically at application
startup.
201Beyond Core Java
A performance lesson that goes beyond batch
🎬 P I C T U R E T H I S One trip or a hundred
You need 100 items from a shop two kilometres away. You could walk there and back 100 times,
carrying one item each trip. Or go once with a list.
Suppose each row needs a lookup in another table. The natural place is the processor:
// In the PROCESSOR: called once per item
```
LedgerEntry entry = ledgerRepository.findByRef(row.ref()); // 1 query per row
```
For a lakh of rows that is a lakh of queries. Each is fast, but each is a round trip. If a round trip costs 1
ms, that alone is 100 seconds.
The writer receives the whole chunk. So collect the keys and fetch them together:
// In the WRITER: called once per chunk of 100
```
Set<String> refs = chunk.getItems().stream().map(Row::ref).collect(toSet());
```
```
Map<String, LedgerEntry> byRef = ledgerRepository.findAllByRefIn(refs) // 1 query per chunk
```
```
.stream().collect(toMap(LedgerEntry::getRef, e -> e));
```
A lakh of queries becomes a thousand. This is the N1 problem from chapter 17 in a different costume,
and the cure is the same: fetch in bulk, not one by one.
🔬 G O I N G D E E P E R Why this is sometimes invisible in testing
On your laptop, with the database on the same machine, a round trip costs a few hundredths of a
millisecond, and the saving barely shows. In production the database is across a network and the
difference is dramatic. If you measure this kind of optimisation, say where the database was. It
shows you understand why the number changed.
When not to use Spring Batch
It is a heavy framework. Skip it when:
The whole task is one or two SQL statements. Use a @Scheduled method.
The volume is small enough to load in memory comfortably.
You need to react to events as they happen. That is a queue or stream, not a batch.
Use it when you have large volumes, need restartability, need skip and retry rules, or need a record of
every run.
Practice
1 A step has chunk size 100 and reads 250 items, all valid. How many times is the writer called, and
how many transactions commit?
202Beyond Core Java
2 In a chunk of 100, item 57 causes the writer to fail with a constraint violation, and that exception is
skippable. Are items 1 to 56 lost?
3 A processor sends a "welcome" SMS for each new customer. Why is that risky in a fault-tolerant
step?
4 You launch a job with the parameter date=2026-11-05 . It completes. You launch it again with the
same parameter and get an exception. Why, and is that good or bad?
```
5 A reader bean uses @Value("#{jobParameters['file']}") and the application fails to start. What is
```
missing?
6 Each row in a 2-lakh-row file needs a price looked up from a products table. The job takes 12
minutes. Where would you look first?
Interview questions
Q What is Spring Batch used for?
Processing large volumes of data in bulk without user interaction: imports, exports, reconciliations,
periodic calculations. It provides chunked transactions, skip and retry, restartability and a record of
each run.
Q Explain chunk-oriented processing.
Items are read and processed one at a time and collected. When the count reaches the chunk size,
the whole group is passed to the writer and the transaction commits. This bounds memory, limits the
cost of a failure to one chunk, and avoids a commit per row.
Q What are ItemReader, ItemProcessor and ItemWriter?
The reader supplies one item at a time and returns null at the end. The processor optionally
transforms or validates one item and can filter it by returning null. The writer receives a list of items
for the chunk and persists them together.
Q What is the difference between a tasklet and a chunk step?
A tasklet executes a single unit of work, such as one SQL statement or a file operation. A chunk step
repeatedly reads, processes and writes items in transactional groups.
Q What is the JobRepository?
The persistence mechanism for batch metadata. It stores job instances, executions, step executions
with their counts and status, and execution contexts used for restart.
Q What is the difference between skip and retry?
Skip is for items that are permanently invalid: the item is recorded and processing continues, up to a
limit. Retry is for transient failures such as a deadlock: the operation is attempted again a limited
number of times.
Q What is StepScope for?
It makes a bean's lifecycle match a step execution, so it is created when the step starts. That allows
late binding of job parameters and step context into readers, processors and writers, and gives each
execution its own instance.
203Beyond Core Java
Q How does Spring Batch support restart?
It saves progress in the execution context after each committed chunk. When a failed job is launched
again with the same parameters, steps that completed are not repeated and the failed step resumes
from the last committed position.
Q Why must batch writers be idempotent?
Because chunks can be rolled back and reprocessed on failure, and jobs can be restarted, the same
item may reach the writer more than once. Idempotent writes, for example upserts, prevent
duplicates.
Q How would you speed up a slow batch job?
Measure first. Then reduce round trips by fetching reference data per chunk instead of per item, use
batched writes, tune the chunk size, make sure the queries are indexed and statistics are fresh, push
set-based work into SQL, and only then consider multi-threaded steps or partitioning.
Cheat sheet · Spring Batch
Job  Step  Chunk  Item.
Reader and processor: per item. Writer: per chunk. One transaction per chunk.
```
Processor returns null = filter. Skippable exception = skip (up to skipLimit ).
```
```
.faultTolerant().skip(X).skipLimit(n).retry(Y).retryLimit(n)
```
Skip bad data. Retry temporary failures.
Chunks may run twice → processor without side effects, writer idempotent.
```
@StepScope + #{jobParameters['x']} for per-run inputs.
```
Metadata in batch_* tables. Same job + same parameters will not rerun once complete.
```
written = items given to the writer, not rows inserted.
```
```
Lookups: per chunk in bulk, not per item.
```
One SQL statement can replace a whole step. Use a tasklet.
☑ B E F O R E YO U M OV E O N , CA N YO U. . .
Explain chunk processing with the answer-sheets picture
Say how often each of reader, processor and writer is called
Explain filter versus skip, and skip versus retry
Explain why a chunk may be processed twice and what that demands of your code
Explain why per-chunk lookups beat per-item lookups
204Beyond Core Java
C H A P T E R 2 3 zqzq23_good_to_knowqzqz
Good to know: logging, caching,
Kafka, microservices, CI
Five topics you should be able to talk about for two minutes each. Enough to
understand a conversation and answer "why did you not use it?"
Part 6 · Good to know ⏱ 1.5 hours
I N T H I S C H A P T E R
How to read this chapter
These topics come up in interviews and at work, but you do not need to be an expert in them to start.
Each section gives you the picture, the vocabulary, and the one trap. Go deeper when a real project
needs it.
Logging
System.out.println has no level, no timestamp, no way to switch it off, and is slow under load. Real
applications use a logging library.
NAME WHAT IT IS
```
SLF4J The API you write against: log.info(...)
```
Logback The implementation that Spring Boot uses by default
Log4j 2 Another implementation. Same idea, different configuration.
You code against SLF4J, so the implementation underneath can change without touching your code.
That is the same idea as JDBC and its drivers.
R E V I S I O N C A R D Logging properly
```
import org.slf4j.Logger;
```
```
import org.slf4j.LoggerFactory;
```
@Service
```
public class PaymentService {
```
```
private static final Logger log = LoggerFactory.getLogger(PaymentService.class);
```
How to read this chapter
Logging
Caching
Kafka and message brokers
Microservices
CI with GitHub Actions
Running in production: three things
Practice
Interview questions
205Beyond Core Java
```
public void pay(long orderId, BigDecimal amount) {
```
```
// {} placeholders. The message is only built IF this level is enabled.
```
```
log.info("Paying order {} amount {}", orderId, amount);
```
// BAD: builds the string every time, even when DEBUG is switched off.
```
// log.debug("Details: " + expensiveToString());
```
```
try {
```
```
gateway.charge(orderId, amount);
```
```
} catch (GatewayException e) {
```
// Pass the exception as the LAST argument to get the full stack trace.
```
log.error("Payment failed for order {}", orderId, e);
```
```
throw e;
```
```
}
```
```
}
```
```
}
```
LEVEL USE FOR ON IN PRODUCTION?
ERROR Something failed and needs attention Yes
```
WARN Unusual, but handled (a retry, a fallback) Yes
```
INFO Important business events: order placed, job finished Yes
DEBUG Detail for diagnosing problems Usually off
TRACE Extremely fine detail Off
```
logging:
```
```
level:
```
```
root: INFO
```
com.tiffinbox: DEBUG # more detail for your own code
org.hibernate.SQL: DEBUG # show the SQL Hibernate runs
⚠ WATC H O U T Never log secrets or personal data
Passwords, card numbers, tokens, OTPs and full phone numbers must not appear in logs. Logs are
copied to many systems and read by many people. A password in a log file is a leaked password.
```
A useful habit: put the id of the thing in every message ( order 42 , job 17 ). A log line you cannot
```
connect to a specific record is nearly useless at 2 am.
Caching
Some data is read constantly and changes rarely: a restaurant's menu, a city list, a product's details.
Asking the database for it on every request is wasted work.
A cache remembers the answer.
206Beyond Core Java
@Configuration
@EnableCaching // switch caching on, once
```
class CacheConfig {}
```
@Service
```
public class MenuService {
```
```
@Cacheable("menus") // first call: run and remember.
```
```
public Menu menuFor(long restaurantId) { // later calls with the same id: skip the method.
```
```
return repository.loadMenu(restaurantId);
```
```
}
```
```
@CacheEvict(value = "menus", key = "#restaurantId") // forget it when it changes
```
```
public void updateMenu(long restaurantId, Menu menu) {
```
```
repository.save(restaurantId, menu);
```
```
}
```
```
}
```
⚠ WATC H O U T The two hard parts
 Invalidation. If you cache the menu and forget to evict when it changes, customers see old
prices. Every cached thing needs an answer to "when does this become wrong, and who clears
it?"
 Several servers. The default cache lives in one server's memory. With three servers you have
three caches that disagree. A shared cache such as Redis solves that.
@Cacheable is proxy-based. You know what that means by now: calls through this skip it.
💡 K E Y I D E A How to talk about a caching result
"Caching cut latency by 30%" invites three questions: which query, how did you measure, and how
do you invalidate? Have all three answers ready before you put a caching number on a resume.
Kafka and message brokers
In chapter 10 you built a job queue in a PostgreSQL table. A message broker is a separate server whose
whole job is passing messages between programs.
Order service
producer ➜
Kafka
topic "orders" ➜
Email service
consumer
The producer does not know or care who reads the message, or when.
Kafka is the best-known one. Its vocabulary:
WORD MEANING
Topic A named stream of messages, such as orders
Partition A topic is split into ordered logs. Order is guaranteed only within one partition.
Offset A message's position in a partition
207Beyond Core Java
WORD MEANING
Producer Writes messages to a topic
Consumer Reads messages from a topic
Consumer group A set of consumers that share the work: each partition goes to one member
What makes Kafka different from an ordinary queue: messages are not deleted when read. They stay in
the log for a configured time. Each consumer group tracks its own offset, so several independent
systems can read the same messages, and a consumer can rewind and replay.
When to use what
```
TABLE AS A QUEUE (CHAPTER 10) KAFKA
```
Extra infrastructure None. You already have the database. A cluster to run and
monitor
Atomic with your data? Yes. The job row is inserted in the same
transaction.
No. Needs the outbox
pattern.
Throughput Fine up to thousands per second Millions per second
Many independent readers,
replay
Awkward Its main strength
💡 K E Y I D E A "Why did you not use Kafka?"
A good answer for a small or medium system: "The work item must be created in the same
transaction as the business data. With a database table that is one transaction. With a separate
broker I would write to the database and then publish, and a crash between the two loses the
message or sends it without the data, so I would need an outbox table anyway. At this volume
PostgreSQL with SKIP LOCKED is simpler and correct. I would move to Kafka if I needed several
independent consumers, replay, or far higher throughput."
The delivery guarantee is the same as before
Kafka consumers are normally at-least-once: after a crash, a consumer may reprocess messages it
had already handled but not yet acknowledged. So consumers must be idempotent. Chapter 10 applies
word for word.
Microservices
A monolith is one application containing all features, deployed as one unit. Microservices split the
system into many small applications, each owning one area and its own database, talking over the
network.
MONOLITH MICROSERVICES
Deploy One thing Many things, independently
208Beyond Core Java
MONOLITH MICROSERVICES
A call between features A method call: fast,
reliable
A network call: slow, can fail
Transactions across
features
One database
transaction
No shared transaction. Needs sagas and eventual
consistency.
Debugging One log, one stack trace A request crosses many services
Team size it suits Small to medium Large organisations with many teams
⚠ WATC H O U T Microservices are an answer to an organisational problem
They let fifty teams deploy without waiting for each other. They do not make code better or faster.
For a small team they add network failures, distributed transactions and operational work, in
exchange for a benefit that team does not need.
A sensible middle path, and a good phrase to know: the modular monolith. One deployable application,
```
with clear internal modules (packages with strict boundaries) that could be split later if the need ever
```
arrives.
If asked "is your project microservices?", an honest "no, it is a modular monolith, because one small
team and one database transaction per use case made that the simpler correct choice" is a much
stronger answer than pretending.
CI with GitHub Actions
Continuous integration means: every time someone pushes code, a server automatically builds it and
runs all the tests. Broken code is caught in minutes, not on release day.
With GitHub Actions you describe the steps in a YAML file inside your repository.
R E V I S I O N C A R D .github/workflows/ci.yml
```
name: CI
```
```
on: # WHEN to run
```
```
push:
```
```
branches: [main]
```
```
pull_request:
```
```
jobs:
```
```
build:
```
runs-on: ubuntu-latest # a fresh Linux machine for every run
```
steps:
```
- uses: actions/checkout@v4 # 1. download the repository
- uses: actions/setup-java@v4 # 2. install Java 21
```
with:
```
```
distribution: temurin
```
java-version: "21"
```
cache: maven # reuse downloaded jars between runs
```
- name: Build and test # 3. the same command you run locally
209Beyond Core Java
```
run: ./mvnw -B verify
```
# Docker is available on the runner, so Testcontainers tests work here.
A green tick next to a commit means: a clean machine that is not yours built this code and every test
passed. A repository with CI passing on each commit tells a reviewer far more than a README that says
"all tests pass".
💡 K E Y I D E A CI and CD
```
CI (continuous integration) builds and tests every change. CD (continuous delivery or deployment)
```
goes further and automatically releases changes that pass. If your workflow only builds and tests,
call it CI. Writing "CI/CD" for a pipeline that deploys nowhere is a small exaggeration that
interviewers notice.
Running in production: three things
 Configuration from the environment. The same jar runs everywhere. Database URLs and secrets
```
come from environment variables (chapter 15, never from code.
```
 Health checks. Add spring-boot-starter-actuator , and GET /actuator/health reports whether the
app and its database connection are up. Hosting platforms call it to decide whether to send traffic or
restart the app.
 Graceful shutdown. server.shutdown=graceful lets in-flight requests finish before the app stops, so
a deploy does not cut customers off mid-request.
Practice
```
1 What is wrong with log.info("User " + user + " logged in with password " + password); ?
```
2 A product's price is cached with @Cacheable . An admin updates the price, but customers keep
seeing the old one. What was forgotten?
3 A Kafka topic has 3 partitions and a consumer group has 5 consumers. How many are doing work?
4 An order service saves an order to its database and then publishes an "order created" message to
a broker. The server crashes between the two. What is the result and what is the standard fix?
5 A four-person team is starting a new product. Someone proposes twelve microservices. Give two
concrete costs they will pay.
Interview questions
Q What is the difference between SLF4J and Logback?
SLF4J is a logging facade: the API that application code calls. Logback is an implementation that
does the actual writing. Coding against SLF4J lets the implementation be replaced without code
changes.
210Beyond Core Java
Q What are the logging levels and when do you use them?
ERROR for failures needing attention, WARN for unexpected but handled situations, INFO for
significant business events, DEBUG for diagnostic detail, and TRACE for very fine detail. Production
usually runs at INFO .
Q How does Cacheable work?
Through a proxy. On a call, it builds a key from the arguments and looks in the named cache. On a hit
it returns the cached value without running the method. On a miss it runs the method and stores the
result. @CacheEvict removes entries.
Q What is the hardest part of caching?
```
Invalidation: making sure stale data is removed or refreshed when the source changes, and doing so
```
consistently across multiple application instances.
Q What is Kafka and how does it differ from a traditional queue?
A distributed log for streaming messages. Messages are appended to partitioned topics and retained
for a configured time instead of being removed when consumed. Each consumer group tracks its
own offset, so multiple groups can read the same data independently and replay it.
Q What is a consumer group?
A set of consumers that cooperate to read a topic. Each partition is assigned to one consumer in the
group, which spreads the load and gives each message to only one member of that group.
Q What are the advantages and disadvantages of microservices?
```
Advantages: independent deployment and scaling, team autonomy, fault isolation, freedom of
```
technology per service. Disadvantages: network latency and failures, no cross-service transactions,
harder testing and debugging, and significant operational overhead.
Q What is continuous integration?
The practice of automatically building and testing every change pushed to the shared repository, so
integration problems are detected immediately.
Cheat sheet · Good to know
```
Log with SLF4J log.info("Order {} placed", id) . Exception as last argument. No secrets.
```
@Cacheable remembers. @CacheEvict forgets. Plan the invalidation first.
```
Kafka: topic → partitions → offsets. Consumer group shares partitions. At-least-once → idempotent
```
consumers.
Table queue = atomic with your data, simple. Kafka = huge scale, many readers, replay.
Microservices solve a many-teams problem and cost network calls and lost transactions. Modular
monolith first.
CI  build and test on every push. ./mvnw -B verify in a workflow file.
```
Production: env-var config, /actuator/health , graceful shutdown.
```
211Beyond Core Java
C H A P T E R 2 4 zqzq24_capstoneqzqz
Build it yourself: the capstone
Reading is over. Now build one small system that uses every chapter. Nothing
teaches like the bug you caused and fixed yourself.
Part 7 · Bring it together ⏱ 2 to 3 weeks
I N T H I S C H A P T E R
The project: TiffinBox Notifier
You will build a small, complete backend. It is deliberately not large. It is deliberately deep: every hard
idea in this book appears in it once.
🎬 P I C T U R E T H I S What it does
A customer places a lunch order through an API. The order is saved, and the customer must
receive an SMS. The SMS provider is slow and sometimes down, so sending happens in the
background, with retries. A customer who taps "Order" twice on a bad connection must get one
order and one SMS, not two.
POST /api/orders
with Idempotency-
Key
➜ One transactionsave order + insert job ➜ Workerclaims with SKIP LOCKED ➜ Fake SMS providerslow, sometimes fails
The rules of the exercise
 Type every line yourself. Use AI to explain an error after 30 minutes of trying, or to review code you
already wrote. Not to write it.
 One milestone at a time. Do not start the next until the "done when" of the current one is true.
 Commit after each milestone with a message that says what works now.
 Keep a notes file. For every bug that costs more than 15 minutes: what you saw, what you thought,
what it actually was. These notes become your interview stories.
The project: TiffinBox Notifier
The rules of the exercise
Milestones
Write the README like an engineer
Experiments worth an afternoon each
A revision schedule for after you finish
212Beyond Core Java
Milestones
Milestone 1 skeleton and database
PART DETAILS
```
Build A Spring Boot project (web, validation, data-jpa, flyway, postgresql). A docker-compose.yml with
```
PostgreSQL. A V1 migration creating customers , orders and jobs .
Done
when
docker compose up starts the database, the app starts, and Flyway reports one migration
applied. ddl-auto is validate .
Revisit Chapters 1, 4, 12, 15
Milestone 2 create and read orders
PART DETAILS
```
Build Entities and repositories. POST /api/orders and GET /api/orders/{id} with request and
```
response records, validation, and a @RestControllerAdvice that returns Problem Details.
Done
when
A valid POST gives 201 with a Location header. A bad body gives 400 listing the fields. An
unknown id gives 404. All three are covered by MockMvc tests.
Revisit Chapters 13, 16, 17, 18
Milestone 3 real tests on a real database
PART DETAILS
Build Testcontainers with @ServiceConnection . A base test class. A @BeforeEach that truncates
tables.
Done
when
./mvnw verify passes on a machine with only Java and Docker. Stop your local database and
the tests still pass.
Revisit Chapters 3, 21
Milestone 4 idempotent order creation
PART DETAILS
Build Require an Idempotency-Key header on the POST. Store it on the order with a unique constraint. A
repeat with the same key and body returns the original order with 200. The same key with a
different body returns 422.
Done
when
A test fires the same request from 10 threads at once through a CountDownLatch , and exactly one
order exists afterwards.
```
Revisit Chapters 6, 7 (upsert), 10
```
213Beyond Core Java
✍ YO U R T U R N Break it
Replace the ON CONFLICT insert with "select by key, then insert if missing". Run the 10-thread test
twenty times. Record how often it fails and write down why in your notes.
Milestone 5 the outbox
PART DETAILS
```
Build In the same transaction that saves the order, insert a row into jobs (type SEND_SMS , the order
```
```
id, status PENDING ).
```
Done
when
```
A test makes the order save fail after the job insert (throw an exception at the end of the service
```
```
method) and asserts that neither row exists.
```
Revisit Chapters 9, 19
Milestone 6 the worker
PART DETAILS
Build A @Scheduled worker. Claim a batch with FOR UPDATE SKIP LOCKED and a 30-second lease, in a
```
short transaction. Call a fake SMS endpoint (write a tiny controller in the same app that sleeps and
```
sometimes returns 500 using HttpClient with timeouts, outside any transaction. Record the
result in a second short transaction.
Done
when
A test with 4 worker threads and 40 jobs shows 40 sends, 40 distinct. Remove SKIP LOCKED , time
it, put it back, time it again, and write both numbers in your notes.
Revisit Chapters 10, 13, 18, 19
Milestone 7 failure handling
PART DETAILS
Build On failure, reschedule with exponential backoff and jitter. After 5 attempts mark the job DEAD .
Honour Retry-After on a 429. Make the lease expire correctly: a job whose worker "died" is
picked up again. Add a claim token so a slow worker cannot overwrite the new owner's result.
Done
when
Tests cover: retry then success, dead after 5 attempts, reclaim after lease expiry, and a stale
worker's result being ignored.
Revisit Chapters 10, 13
Milestone 8 security and ownership
PART DETAILS
Build Users in the database with BCrypt hashes. HTTP Basic. A customer can read only their own
orders. An admin role can list dead jobs and retry one.
Done
when
Tests show 401 without credentials, 404 for someone else's order, 403 for a normal user on the
admin endpoint.
Revisit Chapter 20
214Beyond Core Java
Milestone 9 a nightly import
PART DETAILS
Build A Spring Batch job that imports customers from a CSV, with a skip rule for bad rows and an
idempotent writer.
Done
when
Running the same file twice creates no duplicates, and a file with three bad rows completes with
```
skipCount = 3 .
```
Revisit Chapter 22
Milestone 10 ship it
PART DETAILS
Build A multi-stage Dockerfile . The app added to Compose with a health check. A GitHub Actions
workflow running ./mvnw verify . A README.
Done
when
On a clean clone, docker compose up --build gives a working system, and the CI badge is
green.
Revisit Chapters 2, 4, 23
Write the README like an engineer
A README is the first thing a reviewer reads. A strong one has:
 What it is, in two sentences.
 How to run it: the exact commands.
 How it works: one small diagram and the transaction boundaries.
 Design decisions: "A PostgreSQL table instead of Kafka, because..." Each with the trade-off.
 What is tested, with the interesting tests named.
 Numbers you measured yourself, with the machine and the data size stated.
 Known limitations. Listing what your system does not handle is a sign of understanding, not
weakness.
Experiments worth an afternoon each
Each of these produces a real result you can talk about.
EXPERIMENT WHAT YOU WILL LEARN
Put the HTTP call inside the transaction, shrink the pool to 3, send
10 slow jobs
Pool exhaustion, live
Set jitter to zero, fail 100 jobs at once, look at their retry times The thundering herd
Insert 5 lakh orders, run "latest order per customer" with and
without an index, with EXPLAIN ANALYZE
What an index buys, in your own numbers
215Beyond Core Java
EXPERIMENT WHAT YOU WILL LEARN
Load orders and print each customer's name with SQL logging on,
then fix it with a fetch join
N1, seen and cured
Set the lease to 2 seconds with a 5-second fake SMS Duplicates from an expired lease, and
why idempotency matters
Call a @Transactional method through this and check
whether a rollback happens
Self-invocation, proven
A revision schedule for after you finish
WHEN DO
Next day Reread your notes file. Explain the system aloud for two minutes without looking.
After a week From a blank file, rewrite the claim query and the idempotent insert.
After a month Add one feature you have not built before, in under an hour.
Before any interview Read the cheat sheets at the end of chapters 6, 9, 10, 13 and 19. Reread your notes file.
📌 R E M E M B E R
A project you can rebuild from an empty folder is yours. A project you can only explain is a story
you memorised. Interviewers can tell the difference within five minutes, and so can you.
216Beyond Core Java
C H A P T E R 2 5 zqzq25_interviewqzqz
The interview room
The core Java fundamentals interviewers always open with, the scenario
questions they close with, and how to carry yourself in between.
Part 7 · Bring it together ⏱ 3 hours, then revisit often
I N T H I S C H A P T E R
How interviews for backend freshers usually go
STAGE WHAT THEY CHECK WHERE THIS BOOK HELPS
1. Online test or DSA round Problem solving, basic coding Outside this book. Practise daily.
2. Core Java fundamentals Do you really know the language? This chapter, first half
3. Project discussion Did you build it? Do you understand
it?
Chapters 6, 9, 10, 13, 19 and the
capstone
4. Scenario or design
questions
Can you think about a new problem? This chapter, second half
5. HR or manager round Communication, honesty, attitude The last section
⚠ WATC H O U T The trap of the strong project and the weak basics
A candidate who explains leases and idempotency fluently and then cannot say how a HashMap
works makes the interviewer suspicious of everything that came before. Fundamentals are asked
first because they are a quick honesty check. Do not skip this half because it feels basic.
Every output shown in this chapter was produced by running the code.
Core Java: the questions that always come
equals and hashCode
🤔 PAU S E A N D P R E D I C T
A class has no equals or hashCode . You add two objects with the same field values to a HashSet .
What is the set's size? What if the class overrides only equals ?
How interviews for backend freshers usually go
Core Java: the questions that always come
Scenario questions
Talking about your projects
The master revision map
Rapid-fire self-test
The last page
217Beyond Core Java
✅ A N S W E R
no equals / hashCode: size = 2
equals only: size = 2 <- surprise!
both overridden: size = 1
A HashSet first uses hashCode to pick a bucket, and only then uses equals inside that bucket. With
equals alone, two "equal" objects still have different default hash codes, land in different buckets, and
are never compared.
R E V I S I O N C A R D The equals and hashCode contract
```
public class Customer {
```
```
private final String phone;
```
```
private final String name;
```
```
public Customer(String phone, String name) { this.phone = phone; this.name = name; }
```
@Override
```
public boolean equals(Object o) {
```
```
if (this == o) return true; // same object
```
```
if (!(o instanceof Customer other)) return false; // null or another type
```
```
return phone.equals(other.phone); // what "the same customer" means
```
```
}
```
@Override
```
public int hashCode() {
```
```
return Objects.hash(phone); // MUST use the same fields as equals
```
```
}
```
```
}
```
// THE CONTRACT:
```
// 1. If a.equals(b) is true, then a.hashCode() == b.hashCode() (required)
```
// 2. Equal hash codes do NOT imply equals. Collisions are allowed.
// 3. Override both, or neither. A record does it for you.
How HashMap works
This is asked in almost every Java interview. Be able to say it in one breath.
```
key ➜ hashCode() ➜ index = hashmod table size ➜
```
bucket
```
a small list (or
```
```
tree)
```
```
➜ equals() tofind the key
```
 A HashMap holds an array of buckets. The default size is 16.
```
 put(key, value) calls key.hashCode() , mixes the bits, and uses the result to choose a bucket.
```
```
 If the bucket is empty, the entry goes in. If not (a collision), it walks the entries in that bucket using
```
equals . A match replaces the value. Otherwise the new entry is added to the bucket.
```
 get(key) does the same: hash to a bucket, then equals to find the entry.
```
```
 When the map is 75% full (the load factor, 0.75, the array doubles and entries are redistributed.
```
That is a resize.
```
 Since Java 8, a bucket that grows past 8 entries (in a table of at least 64 buckets) turns from a
```
```
linked list into a balanced tree, so the worst case is O(log n) and not O(n).
```
218Beyond Core Java
OPERATION AVERAGE WORST CASE
```
get / put O1 O(log n) since Java 8
```
⚠ WATC H O U T Never change a key after putting it in the map
```
Q key = new Q("a");
```
```
map.put(key, "v");
```
```
key.n = "b"; // the field used in hashCode changes
```
```
map.get(key); // null <- looks in the bucket for "b"
```
```
map.get(new Q("a")); // null <- right bucket, but the stored key is now "b"
```
```
map.size(); // 1 <- the entry is still in there, unreachable
```
The entry is lost inside the map. This is why keys should be immutable: String , Integer , records.
Strings
```
String s1 = "java";
```
```
String s2 = "java";
```
```
String s3 = new String("java");
```
```
s1 == s2 // true same object from the STRING POOL
```
```
s1 == s3 // false "new" forces a separate object
```
```
s1.equals(s3) // true same characters
```
```
s1 == s3.intern() // true intern() returns the pooled one
```
QUESTION ANSWER
```
== versus equals ? == compares references (is it the same object?. equals compares
```
content.
Why is String immutable? Safe to share between threads, safe as a HashMap key, allows the string
pool, and secure: a file path or URL cannot be changed after it was
checked.
String versus StringBuilder
versus StringBuffer ?
String cannot change. StringBuilder can, and is fast but not thread-
safe. StringBuffer is a synchronised, slower StringBuilder .
```
What does s.concat("x") do to
```
s ?
```
Nothing. It returns a new string. String t = "a"; t.concat("b");
```
leaves t as "a" .
The Integer cache
```
Integer a = 127, b = 127; a == b // true
```
```
Integer c = 128, d = 128; c == d // false (!!)
```
```
c.equals(d) // true
```
Java caches Integer objects from 128 to 127. Outside that range each one is a new object, and ==
compares references. Always compare wrapper objects with equals .
219Beyond Core Java
Collections at a glance
ORDERED? DUPLICATES? LOOKUP USE WHEN
ArrayList By position Yes By index O1,
```
search O(n)
```
The default list
```
LinkedList By position Yes O(n) Rarely. Frequent adds and removes
```
at the ends.
HashSet No No O1 "Have I seen this?"
LinkedHashSet Insertion
order
No O1 A set that remembers order
```
TreeSet Sorted No O(log n) A sorted set, range queries
```
HashMap No Keys unique O1 The default map
LinkedHashMap Insertion
order
Keys unique O1 Predictable iteration, simple
caches
TreeMap Sorted by
key
```
Keys unique O(log n) Sorted keys, "nearest" lookups
```
⚠ WATC H O U T Removing while iterating
```
for (Integer x : list) if (x == 2) list.remove(x); // ConcurrentModificationException
```
```
list.removeIf(x -> x == 2); // correct -> [1, 3, 4]
```
The for-each loop uses an iterator that notices the list changed underneath it. Use removeIf , or
```
the iterator's own remove() .
```
Twelve one-line answers to have ready
Q What are the four pillars of OOP?
```
Encapsulation: hide data behind methods. Inheritance: a class reuses and extends another.
```
```
Polymorphism: one call, different behaviour depending on the actual object. Abstraction: expose
```
what something does, hide how.
Q Abstract class versus interface?
A class can extend one abstract class and implement many interfaces. An abstract class can hold
```
state (fields) and constructors. An interface defines a contract, and since Java 8 can have default
```
methods but still no instance state. Use an interface for a capability, an abstract class for shared base
behaviour with state.
Q Overloading versus overriding?
```
Overloading: same method name, different parameters, in the same class, chosen at compile time.
```
```
Overriding: a subclass replaces a parent's method with the same signature, chosen at run time by the
```
object's real type.
220Beyond Core Java
Q final, finally and finalize?
```
final : a variable that cannot be reassigned, a method that cannot be overridden, a class that cannot
```
be extended. finally : a block that runs after try whether or not an exception occurred. finalize :
a deprecated method once called before garbage collection. Do not use it.
Q Does a final List mean the list cannot change?
No. final stops the variable being pointed at a different list. The list's contents can still change:
```
final List<String> l = new ArrayList<>(); l.add("ok"); works. For an unchangeable list use
```
```
List.of(...) or List.copyOf(...) .
```
Q Checked versus unchecked exceptions?
```
Checked exceptions ( IOException ) must be declared or caught, and are checked by the compiler.
```
```
Unchecked ones extend RuntimeException ( NullPointerException , IllegalStateException ) and
```
need no declaration. Remember from chapter 19 Spring rolls back only on unchecked exceptions by
default.
Q If a try block returns, does finally still run?
```
Yes. try { return 1; } finally { System.out.println("finally runs"); } prints "finally runs" and
```
then returns 1. The only exceptions are the JVM exiting or the thread being killed.
Q Stack versus heap?
Each thread has its own stack holding method calls and local variables. All objects live on the shared
heap. A local variable holding an object is a reference on the stack pointing into the heap. That is why
locals are thread-safe and shared objects are not.
Q What is garbage collection?
The JVM automatically frees objects that are no longer reachable from any live reference. You do not
free memory by hand, but you can still leak it by keeping references you no longer need, for example
in a static collection that only grows.
Q What is the difference between == and equals for objects?
== is true only if both references point to the same object. equals compares according to the
class's definition, which for String , wrapper types and records means content.
Q What is immutability and why is it useful?
An immutable object cannot change after construction. It is automatically thread-safe, safe as a map
key, and easier to reason about. Make a class immutable with final fields, no setters, and defensive
copies of mutable inputs. Records do most of this.
Q What is the difference between Comparable and Comparator?
```
Comparable is implemented by the class itself to define its natural order ( compareTo ). A Comparator
```
```
is a separate object defining some other order, such as Comparator.comparing(Order::amount) . Use
```
Comparable for the one obvious order and comparators for everything else.
221Beyond Core Java
SOLID in one table
LETTER PRINCIPLE IN PLAIN WORDS YOU HAVE SEEN IT IN
S Single
responsibility
A class should have one reason to
change
Controller, service, repository layers
O Open/closed Add behaviour without editing
existing code
A new Notifier implementation, no
change to callers
L Liskov substitution A subclass must work anywhere
its parent does
Any ItemWriter works in a step
I Interface
segregation
Small focused interfaces beat one
huge one
ItemReader , ItemProcessor ,
ItemWriter
D Dependency
inversion
Depend on interfaces, not
concrete classes
Constructor injection of
PaymentGateway
Design patterns you have already used
PATTERN IDEA WHERE IT APPEARED IN THIS BOOK
Singleton One instance for the whole app Every Spring bean, by default
Factory A method creates objects so callers
need not know how
@Bean methods,
Executors.newFixedThreadPool
```
Builder Build a complex object step by step HttpRequest.newBuilder() , StepBuilder
```
Strategy Swap an algorithm behind an
interface
PasswordEncoder , Comparator , different
Notifier s
Proxy A stand-in that adds behaviour around
the real object
@Transactional , @Cacheable , lazy loading
Template method A fixed skeleton with your step
plugged in
JdbcTemplate , TransactionTemplate
Observer Publish an event, listeners react ApplicationEventPublisher +
@EventListener
Chain of
responsibility
A request passes through a line of
handlers
Servlet filters, the security filter chain
When asked "which design patterns have you used?", naming where you used one is worth far more
than reciting definitions.
Scenario questions
These have no single right answer. The interviewer wants to watch you think. A reliable structure:
Clarify
ask 12 questions ➜
Simple version
first ➜
What can go
wrong? ➜ Improve it ➜ Trade-offs
222Beyond Core Java
"Two users book the last seat at the same time. How do you prevent a double booking?"
A strong answer walks through the layers:
 Name the bug: check-then-act. Both read "1 seat left", both book.
 Simplest fix: one atomic statement. update shows set seats = seats - 1 where id = ? and seats >
0 , and check that one row was updated.
 If logic is needed between read and write: select ... for update on the show row, inside a
transaction.
```
 Last line of defence: a unique constraint on (show_id, seat_number) , so even a bug cannot store
```
two bookings for one seat.
 Trade-off: pessimistic locking makes others wait. Optimistic locking makes the loser retry. For a hot
row like a popular show, waiting briefly is better.
"An API endpoint has become slow. How do you find out why?"
 Measure, do not guess. Which endpoint, how slow, since when, for everyone or some users?
 Find where the time goes: logs with timings, then the database. Turn on SQL logging and count the
queries for one request.
```
 Common culprits, in order of likelihood N1 queries. A missing index (check EXPLAIN ANALYZE for a
```
```
Seq Scan ). A slow external call with no timeout. Loading too much data (no pagination). Lock waits.
```
Connection pool exhaustion.
 Fix one thing and measure again.
"How would you design a rate limiter?"
 Clarify: per user or per IP? What limit? One server or many?
 Simple: a ConcurrentHashMap from key to a counter and window start. Fixed window.
 What goes wrong: bursts at the window edge. Memory growth, so old entries must be evicted. With
several servers each has its own count.
 Improve: token bucket for smoother behaviour. A shared store such as Redis for multiple servers.
 Response: 429 Too Many Requests with a Retry-After header.
"A customer was charged twice. What could have caused it and how do you prevent it?"
 Cause: a retry. The first request succeeded and its response was lost, or the user double-tapped, or
a worker's lease expired and another worker repeated the job.
 Prevention: an idempotency key per payment intent, stored under a unique constraint. INSERT ...
ON CONFLICT DO NOTHING . Return the original result on a repeat.
 Downstream: pass the same key to the payment gateway, which deduplicates too.
 Detection: a reconciliation job that compares your records with the gateway's settlement file.
"What happens when you type a URL and press Enter?"
A classic. Keep it to the main steps unless asked to go deeper.
 DNS turns the domain name into an IP address.
 The browser opens a TCP connection to that address, and for HTTPS does a TLS handshake to set
up encryption.
223Beyond Core Java
 It sends an HTTP request: method, path, headers.
 The request reaches a load balancer, which picks a server.
```
 On the server: Tomcat assigns a thread, the request passes the filter chain (security), the
```
DispatcherServlet finds the controller, the service runs in a transaction, the repository queries the
database.
 The result is turned into JSON and returned with a status code.
 The browser renders it.
Notice that steps 5 and 6 are this entire book.
Talking about your projects
The two-minute structure
STEP SAY EXAMPLE OPENING
1. The
problem
Why this is hard, in plain words "Sending an SMS looks trivial until the provider is slow or
the customer taps twice."
2. What it
does
One sentence "It accepts orders and reliably notifies customers in the
background."
3. One hard
thing
The interesting part, in detail "Workers claim jobs with SKIP LOCKED and a lease,
so..."
4. Proof A test or a number you measured "A test races four workers over 40 jobs and checks none
is sent twice."
5. Limits What it does not handle, what you
would do next
"It is at-least-once, so the handler is idempotent. At
higher volume I would..."
Pick one hard thing. Listing eight features sounds like reading a brochure. Explaining one deeply
sounds like someone who built it.
When they ask about a number
Always answer in this shape: what was measured, on what machine, with how much data, how many
runs, before and after.
Here is one built from a measurement in chapter 8 of this book:
"The query for the ten oldest pending orders went from about 7 ms to 0.05 ms, on a table of
ten lakh rows in PostgreSQL 16 on one machine, when I replaced a plain index on status with a
partial index on the pending rows. The old plan fetched all 20,000 pending rows and sorted
them. The new one reads ten index entries and stops."
A number you cannot explain is worse than no number.
224Beyond Core Java
When they ask "did you use AI?"
⚠ WATC H O U T Tell the truth
Lying here is the one mistake that ends an interview outright, and it is easy to catch: one "change
this in front of me" does it.
AI assistance is normal in 2026. What an interviewer needs to know is whether you understand and can
change the code. An answer that works:
"Yes, I used AI tools while building it, the way I would use documentation or a senior's review. I
then rewrote the core parts myself until I could do them from a blank file. I am happy to write
the claim query now, or add a feature live."
Then let them choose. The offer to do it live is what makes the answer strong, so only make it once it is
true.
When you do not know
It will happen in every interview. It is not the failure. Bluffing is.
 Say what you do know that is close: "I have not used Kafka, but I know it is a partitioned log with
consumer groups."
 Reason toward an answer aloud, and call it a guess.
 Say how you would find out.
"I do not know, but here is how I would think about it" is a good answer. A confident wrong answer
makes them doubt your right ones.
In a live coding round
 Repeat the task in one sentence and ask a clarifying question.
 State your plan in two or three steps before typing.
 Start with the simplest thing that works, then improve.
 Talk as you go. Silence looks like being stuck.
 Test it with one normal case and one edge case.
 When finished, name one thing you would improve with more time.
The master revision map
The night before an interview, this is the page.
CHAPTER THE THREE THINGS TO BE ABLE TO SAY
6 Concurrency The lost-update timeline for count++ . volatile gives visibility, not atomicity. Virtual
threads help waiting, not computing.
```
7 SQL Execution order of a query. Inner versus left join. Top-N per group with row_number() .
```
8 Indexes Leftmost-prefix rule. When an index is ignored. Partial indexes and stale statistics.
225Beyond Core Java
CHAPTER THE THREE THINGS TO BE ABLE TO SAY
9 Transactions ACID with an example each. What read committed and repeatable read guarantee. MVCC
readers and writers do not block each other.
10 Locking The five tools. SKIP LOCKED is for throughput, the lock for correctness. Leases cause at-
least-once, so be idempotent.
13 HTTP Idempotent methods. 401 versus 403, 409, 422. Timeouts on every outgoing call.
15 Spring core Dependency injection and why. Singleton beans must be stateless. Proxies add
behaviour.
17 JPA The persistence context and dirty checking. LazyInitializationException . N1 and
the fetch-join fix.
19 Spring
transactions
The proxy. Self-invocation. Checked exceptions do not roll back. No slow calls inside.
20 Security Authentication versus authorization. BCrypt and salt. The ownership check.
22 Batch Reader and processor per item, writer per chunk. Skip versus retry. Chunks can run
twice.
Rapid-fire self-test
Cover the answers. Say each aloud in under 20 seconds.
1 What does count++ really do, and why is it unsafe across threads?
```
2 where id not in (subquery) returns nothing unexpectedly. Why?
```
```
3 An index exists on (a, b) . Can where b = 5 use it?
```
4 What does read committed guarantee?
5 What happens without SKIP LOCKED in a queue query that uses FOR UPDATE ?
6 Why does a lease mean a job may run twice?
7 Which HTTP status for "valid login, not allowed"?
8 Why does @Transactional do nothing when called through this ?
9 A @Transactional method throws IOException . Commit or rollback?
10 What is the N1 problem?
11 Why BCrypt and not SHA256 for passwords?
12 In Spring Batch, how often is the writer called?
13 A HashSet contains two "equal" objects. What was forgotten?
14 What is idempotency, in one sentence?
15 Why must every outgoing HTTP call have a timeout?
226Beyond Core Java
The last page
You started this book knowing core Java. You now know how projects are built and tested, how data is
stored safely when many people touch it at once, how programs talk over HTTP, and how Spring ties it
together without magic.
Knowing it and being able to do it are still two different things, and only one of them gets you hired. So:
📌 R E M E M B E R
Close the book. Open an empty folder. Build the capstone. When something breaks, and it will, that
is the real lesson starting.
# LF-15 "Why Arsenal and Tottenham Hate Each Other" (5 Dec 2026). Template: LF-07 v2 lines.py.
# L rows: (act, beat, show, say_or_None, gap, vis). Act 0 = cold open.
# show: *word* = yellow highlight (also on-screen caption). say: TTS text when it differs (years spelled out etc.).
# vis: what the right-hand stage shows from this line; None = keep the previous stage. Kinds as LF-07, plus:
#   ("vs", sub)                          both crests big, already moving on frame 0
#   ("map", step)                        drawn London map: "woolwich" | "move" | "dist"
#   ("table", title, [(pos, name, hi)])  league-table rows (hi: 0 plain, 1 yellow, 2 red)
#   ("score", home, hs, away, as, date, note)  scoreline card with crests
#   ("vote", [(club, votes, crest|None)]) ballot bars (votes count up)
# Every fact here is in ../FACTS.md with two sources; anything not there was cut.
KICK = {0: "NORTH LONDON DERBY", 1: "CH.1 · THE MOVE", 2: "CH.2 · THE VOTE", 3: "CH.3 · THE GRUDGE"}
L = [
# ---------------- COLD OPEN: claim by 0.5 s, stakes, open loop (paid off in ch.2 + verdict)
(0,"c_hook","Arsenal weren't even from *north London*.",None,0.2,("vs","ARSENAL · TOTTENHAM")),
(0,"c_hook","In *1913* they moved across the city, about *four miles* from Tottenham.","In nineteen thirteen they moved across the city, about four miles from Tottenham.",0.25,("map","dist")),
(0,"c_hook","Six years later, a vote sent Spurs *down* and Arsenal *up*. *18* votes to *8*.","Six years later, a vote sent Spurs down, and Arsenal up. Eighteen votes to eight.",0.3,("vote",[("ARSENAL",18,"arsenal"),("TOTTENHAM",8,"spurs")])),
(0,"c_loop","For over a century it's been *alleged* that vote was fixed. Was it?",None,0.3,("stamp","FIXED?","#F2C200",None)),
(0,"c_loop","If you support either club, this is why the north London derby is never just a game.",None,0.25,("chips",["THE MOVE · 1913","THE VOTE · 1919","100 YEARS OF GRUDGES"])),
(0,"c_loop","On *6 December 2026*, they meet for the *200th* time.","On the sixth of December twenty twenty-six, they meet for the two hundredth time.",0.3,("count",0,200,"{:,}","COMPETITIVE MEETING No.")),
(0,"c_title","So why do Arsenal and Tottenham *hate* each other?",None,0.9,("chapter","","WHY DO ARSENAL AND TOTTENHAM HATE EACH OTHER?")),
# ---------------- ACT 1: THE MOVE
(1,"a1card","Chapter one. *The move.*",None,0.5,("chapter","1","THE MOVE")),
(1,"a1wool","Arsenal started out as *Woolwich Arsenal*, south of the Thames, in south-east London.",None,0.3,("map","woolwich")),
(1,"a1wool","By *1910*, the club had gone into voluntary liquidation.","By nineteen ten, the club had gone into voluntary liquidation.",0.3,("stamp","LIQUIDATION","#D7261E","arsenal")),
(1,"a1wool","It was saved by a businessman, *Henry Norris*, a mayor of Fulham.",None,0.3,("chips",["HENRY NORRIS","BUSINESSMAN","MAYOR OF FULHAM"])),
(1,"a1wool","And Woolwich Arsenal had just finished *bottom* of the First Division, in *1913*.","And Woolwich Arsenal had just finished bottom of the First Division, in nineteen thirteen.",0.3,("table","DIVISION ONE · 1912-13",[(19,"…",0),(20,"WOOLWICH ARSENAL",2)])),
(1,"a1move","Norris wanted bigger crowds. So in *1913*, he moved the club north, to *Highbury*.","Norris wanted bigger crowds. So in nineteen thirteen, he moved the club north, to Highbury.",0.3,("map","move")),
(1,"a1move","That put Arsenal about *four miles* from Tottenham's ground, *White Hart Lane*.",None,0.35,("map","dist")),
(1,"a1move","The new ground was built on the playing fields of a divinity college.",None,0.3,("stamp","HIGHBURY · 1913","#F2C200","arsenal")),
(1,"a1move","If you're a Spurs fan, picture it: a club from the other side of the river, setting up just down your road.",None,0.35,None),
(1,"a1obj","Tottenham objected. With Clapton Orient, they asked the Football League to *stop* the move.",None,0.3,("stamp","OBJECTION","#D7261E","spurs")),
(1,"a1obj","The League said it had no power to block it. On *1 March 1913*, it confirmed the move could go ahead.","The League said it had no power to block it. On the first of March nineteen thirteen, it confirmed the move could go ahead.",0.3,("stamp","APPEAL REJECTED","#F2C200",None)),
(1,"a1obj","So from that summer, they were neighbours.",None,0.35,("vs","NEIGHBOURS · 1913")),
(1,"a1hook","But a new neighbour is only annoying. What happened six years later is why it turned into *hatred*.","But a new neighbour is only annoying. What happened six years later is why it turned into hatred.",0.8,("stamp","1919","#F2C200",None)),
# ---------------- ACT 2: THE VOTE
(2,"a2card","Chapter two. *The vote.*",None,0.5,("chapter","2","THE VOTE")),
(2,"a2war","In *1915*, league football stopped for the First World War.","In nineteen fifteen, league football stopped for the First World War.",0.3,("big","1915","LAST SEASON BEFORE THE WAR","#F2C200")),
(2,"a2war","In that last season, Tottenham finished *bottom* of the First Division.",None,0.3,("table","DIVISION ONE · 1914-15",[(18,"…",0),(19,"CHELSEA",0),(20,"TOTTENHAM",2)])),
(2,"a2war","Arsenal finished *sixth* in Division Two. Nowhere near promotion.",None,0.35,("table","DIVISION TWO · 1914-15",[(1,"DERBY",0),(2,"PRESTON",0),(3,"BARNSLEY",0),(6,"ARSENAL",1)])),
(2,"a2exp","Then, in *1919*, the League decided to grow the First Division from *20* clubs to *22*.","Then, in nineteen nineteen, the League decided to grow the First Division from twenty clubs to twenty-two.",0.3,("count",20,22,"{:,}","CLUBS IN DIVISION ONE")),
(2,"a2exp","Derby and Preston went up as normal. Chelsea, who'd finished second from bottom, were kept up.",None,0.3,("chips",["DERBY · UP","PRESTON · UP","CHELSEA · KEPT UP"])),
(2,"a2exp","That left *one* place. Spurs wanted to stay up. Barnsley, third in Division Two, wanted it too.",None,0.3,("big","1","PLACE LEFT","#F2C200")),
(2,"a2exp","Tottenham reportedly wrote to every league club to make their case.",None,0.3,("chips",["TOTTENHAM'S LETTER","TO EVERY CLUB"])),
(2,"a2exp","But Arsenal's chairman, the well-connected Henry Norris, was pushing hard too.",None,0.3,None),
(2,"a2exp","His argument: Arsenal were the first southern club to join the Football League, back in *1893*.","His argument: Arsenal were the first southern club to join the Football League, back in eighteen ninety-three.",0.3,("big","1893","FIRST SOUTHERN CLUB IN THE LEAGUE","#F2C200")),
(2,"a2exp","Never mind that Barnsley, and Wolves, had finished above them.",None,0.3,("table","DIVISION TWO · 1914-15",[(3,"BARNSLEY",1),(4,"WOLVES",1),(5,"…",0),(6,"ARSENAL",0)])),
(2,"a2exp","And so did *Arsenal*.",None,0.3,("logo","arsenal")),
(2,"a2vote","In *March 1919*, the clubs voted.","In March nineteen nineteen, the clubs voted.",0.25,None),
(2,"a2vote","Arsenal *18*. Tottenham *8*. Barnsley *5*. Wolves *4*.","Arsenal, eighteen. Tottenham, eight. Barnsley, five. Wolves, four.",0.3,("vote",[("ARSENAL",18,"arsenal"),("TOTTENHAM",8,"spurs"),("BARNSLEY",5,None),("WOLVES",4,None)])),
(2,"a2vote","Arsenal were in. Tottenham were *relegated*.",None,0.3,("stamp","RELEGATED","#D7261E","spurs")),
(2,"a2vote","And Arsenal have stayed in the top flight ever since.",None,0.4,("big","1919 →","IN THE TOP FLIGHT EVER SINCE","#F2C200")),
(2,"a2why","So, was it fixed? Here's what's known.",None,0.3,("stamp","FIXED?","#F2C200",None)),
(2,"a2why","It has often been *alleged* that Norris influenced the League's president, *John McKenna*, who backed Arsenal.",None,0.3,("chips",["ALLEGED:","NORRIS → McKENNA","McKENNA BACKED ARSENAL"])),
(2,"a2why","Some have gone further and *alleged* backroom deals.",None,0.3,None),
(2,"a2why","None of it has ever been *proven*.",None,0.35,("verdict","NOT PROVEN","#2f9e5b","THE ALLEGATIONS")),
(2,"a2why","And Arsenal's own history notes that the newspapers of the time didn't report McKenna's speech at all.",None,0.35,("quote","None made any mention of McKenna's suggestion that we should be elected ahead of Tottenham.","arsenal.com, 2025")),
(2,"a2back","As for Spurs, they won Division Two the very next season, and came straight back up.",None,0.35,("stamp","CHAMPIONS · 1919-20","#F2C200","spurs")),
(2,"a2hook","But the damage was done. And the next hundred years gave both sides *plenty* more.",None,0.8,("chips",["1971","1991","2001","2004","2017"])),
# ---------------- ACT 3: THE GRUDGE, THE NUMBERS, THE VERDICT
(3,"a3card","Chapter three. *A century of grudges.*",None,0.5,("chapter","3","A CENTURY OF GRUDGES")),
(3,"a3war","First, a strange truce. In the Second World War, Highbury was taken over for air raid precautions.",None,0.3,("stamp","HIGHBURY · A.R.P.","#D7261E",None)),
(3,"a3war","So Arsenal played their home games at *White Hart Lane*.",None,0.4,("vs","ARSENAL'S HOME · WHITE HART LANE")),
(3,"a3_71","Then, *3 May 1971*. Arsenal needed a win or a goalless draw at White Hart Lane to be champions.","Then, the third of May, nineteen seventy-one. Arsenal needed a win, or a goalless draw, at White Hart Lane to be champions.",0.3,("score","TOTTENHAM",0,"ARSENAL",1,"3 MAY 1971 · WHITE HART LANE","TITLE WON AT THE LANE")),
(3,"a3_71","Ray Kennedy headed in late. Arsenal won the league on Spurs' ground, and went on to win the *Double*.",None,0.35,("stamp","THE DOUBLE","#F2C200","arsenal")),
(3,"a3_91","Spurs had their day in *1991*: the first FA Cup semi-final between them, at Wembley. Spurs won *3–1*.","Spurs had their day in nineteen ninety-one: the first F A Cup semi-final between them, at Wembley. Spurs won three one.",0.3,("score","TOTTENHAM",3,"ARSENAL",1,"FA CUP SEMI-FINAL · WEMBLEY · 1991","SPURS WENT ON TO WIN THE CUP")),
(3,"a3_91","Arsenal got revenge in the next two semi-finals: *1993* at Wembley, and *2001* at Old Trafford.","Arsenal got revenge in the next two semi-finals: nineteen ninety-three at Wembley, and two thousand and one at Old Trafford.",0.3,("chips",["1993 · ARSENAL 1-0","2001 · ARSENAL 2-1"])),
(3,"a3_01","In *2001*, Spurs captain *Sol Campbell* let his contract run out, and joined Arsenal on a *free transfer*.","In two thousand and one, Spurs captain Sol Campbell let his contract run out, and joined Arsenal on a free transfer.",0.3,("stamp","FREE","#F2C200","arsenal")),
(3,"a3_01","When he went back to White Hart Lane, Spurs fans called him *Judas*.",None,0.35,("stamp","“JUDAS”","#D7261E","spurs")),
(3,"a3_04","*25 April 2004*. Arsenal, unbeaten all season, needed a point at White Hart Lane.","The twenty-fifth of April, two thousand and four. Arsenal, unbeaten all season, needed a point at White Hart Lane.",0.25,("score","TOTTENHAM",2,"ARSENAL",2,"25 APRIL 2004 · WHITE HART LANE","TITLE WON AT THE LANE · AGAIN")),
(3,"a3_04","It finished *2–2*. Arsenal were champions on Spurs' ground, for the second time.","It finished two all. Arsenal were champions on Spurs' ground, for the second time.",0.3,None),
(3,"a3_04","Seven months later, the same ground saw the highest-scoring derby ever: Tottenham *4*, Arsenal *5*.","Seven months later, the same ground saw the highest-scoring derby ever. Tottenham four, Arsenal five.",0.35,("score","TOTTENHAM",4,"ARSENAL",5,"13 NOV 2004 · WHITE HART LANE","HIGHEST-SCORING DERBY")),
(3,"a3_17","Arsenal fans even celebrate a day for it: *St Totteringham's Day*, when Spurs can no longer finish above them.",None,0.3,("stamp","ST TOTTERINGHAM'S DAY","#F2C200","arsenal")),
(3,"a3_17","Until *2017*. Spurs won the last derby at White Hart Lane *2–0*, and finished above Arsenal for the first time in *22* seasons.","Until twenty seventeen. Spurs won the last derby at White Hart Lane, two nil, and finished above Arsenal for the first time in twenty-two seasons.",0.4,("count",0,22,"{:,}","SEASONS · SPURS FINALLY ABOVE · 2017")),
(3,"a3_17","If you're an Arsenal fan, it's 1971 and 2004 you remember. If you're Spurs, it's 1991 and 2017.","If you're an Arsenal fan, it's nineteen seventy-one and two thousand and four you remember. If you're Spurs, it's nineteen ninety-one and twenty seventeen.",0.35,("chips",["ARSENAL · 1971 · 2004","SPURS · 1991 · 2017"])),
(3,"a3_now","Lately, it has swung Arsenal's way: they won the last *five* derbies. Spurs' last win was *3–0*, in May 2022.","Lately, it has swung Arsenal's way: they won the last five derbies. Spurs' last win was three nil, in May twenty twenty-two.",0.3,("chips",["LAST 5 · ARSENAL WINS","SPURS' LAST WIN · 3-0 · MAY 2022"])),
(3,"a3_now","And the trophy cabinets tell two different stories. League titles: Arsenal *14*, Spurs *2*. European trophies: Spurs *4*, Arsenal *2*.","And the trophy cabinets tell two different stories. League titles: Arsenal fourteen, Spurs two. European trophies: Spurs four, Arsenal two.",0.35,("chips",["LEAGUE · ARSENAL 14 · SPURS 2","EUROPE · SPURS 4 · ARSENAL 2","AS OF DEC 2026"])),
(3,"a3num","So where does it stand? *199* competitive meetings since 1909.","So where does it stand? One hundred and ninety-nine competitive meetings since nineteen oh nine.",0.25,("count",0,199,"{:,}","COMPETITIVE MEETINGS · 1909-2026")),
(3,"a3num","Arsenal *86* wins. Spurs *61*. *52* draws.","Arsenal, eighty-six wins. Spurs, sixty-one. Fifty-two draws.",0.3,("bars",[("ARSENAL",86,"#D7261E","arsenal","86"),("DRAWS",52,"#8a8f99",None,"52"),("SPURS",61,"#E8EAF0","spurs","61")],"ALL COMPETITIONS · BEFORE 6 DEC 2026")),
(3,"a3num","And in all that time, they've never met in a cup final.",None,0.3,("big","0","CUP FINALS BETWEEN THEM","#F2C200")),
(3,"a3verdict","So, was 1919 a fix? It has been alleged for more than a hundred years. It has never been proven.","So, was nineteen nineteen a fix? It has been alleged for more than a hundred years. It has never been proven.",0.4,("verdict","NOT PROVEN","#2f9e5b","1919")),
(3,"a3verdict","Here's our verdict. The move made them neighbours. The vote made them rivals. And every derby since has kept it alive.",None,0.5,("chips",["1913 · NEIGHBOURS","1919 · RIVALS","200 GAMES · STILL ALIVE"])),
(3,"a3cta","Now you decide. Who started it? Comment *SPURS* or *ARSENAL*.",None,0.4,("vs","WHO STARTED IT?")),
(3,"a3cta","And to see the rule that let Sol Campbell walk for free, watch our Bosman story next.",None,1.0,("next","THE BOSMAN RULING")),
]

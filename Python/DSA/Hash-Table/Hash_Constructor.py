class removed_type:
    pass

class HashTable:
    def __init__(self, initial_capacity=1013, load=0.7):
        self.capacity = initial_capacity
        self.size = 0
        self.load_factor_threshold = load
        self.table = [None] * self.capacity

    # The H function will convert the key value to integer
    def H(self, x, table_size=None) -> int:
        """
        Takes in a variable of any data type and converts it into index value
        Args: x: Any data type variable, example string, integer, etc.
        Returns: Integer
        """
        if not table_size:
            table_size = self.capacity
        chars = str(x)
        index = 0
        for i, char in enumerate(chars):
            index += ((97 * (ord(char)) + 89 * i + 83949) ^ (23 * i + 73 * i ** 2 + 37 * i ** 3 + 34927))
        return index % table_size

    def _should_resize(self):
        """Check if the table should be resized based on a Hash-Table factor"""
        return self.size >= self.capacity * self.load_factor_threshold

    def search(self, key):
        index = self.H(key)
        original_index = index
        while self.table[index] is not None:
            if type(self.table[index]) is not removed_type and self.table[index][0] == key:
                return self.table[index]
            index = (index + 1) % self.capacity
            if index == original_index:  # Full loop completed
                break
        return None

    def insert(self, item):
        found = self.search(item[0])
        if found is not None:
            return None
        index = self.H(item[0])
        original_index = index
        while self.table[index] is not None and not isinstance(self.table[index], removed_type):
            index = (index + 1) % self.capacity
            if index == original_index:  # Table is full
                return None
        self.table[index] = item
        self.size += 1

        if self._should_resize():
            self.resize()
        return f"Inserted {item}"

    def delete(self, key):
        index = self.H(key)
        original_index = index
        while self.table[index] is not None:
            if type(self.table[index]) is not removed_type and self.table[index][0] == key:
                self.table[index] = removed_type()
                self.size -= 1
                return f"Deleted {key}"
            index = (index + 1) % self.capacity
            if index == original_index:
                break
        return "Key does not exist"

    def resize(self, new_capacity=None):
        """Resize and rehash the table with better capacity management"""
        old_table = self.table
        old_capacity = self.capacity

        self.capacity = old_capacity * 2 - 3 if new_capacity is None else new_capacity
        self.size = 0

        self.table = [None] * self.capacity
        for item in old_table:
            if item is not None and not isinstance(item, removed_type):
                self.insert(item)

    def __len__(self):
        """Return the number of items in the table"""
        return self.size

    def __contains__(self, key):
        """Support 'in' operator"""
        return self.search(key) is not None

# Comprehensive list of most common English words for hash function testing
'''
common_words = [
    # Most frequent 1-2 letter words
    "a", "i", "to", "of", "in", "it", "is", "be", "as", "at", "so", "we", "he", "by", "or", "on", "do", "if", "me",
    "my", "up", "an", "go", "no", "us", "am", "ox", "ow",

    # Common 3-letter words
    "the", "and", "for", "are", "but", "not", "you", "all", "can", "had", "her", "was", "one", "our", "out", "day",
    "get", "has", "him", "his", "how", "man", "new", "now", "old", "see", "two", "way", "who", "boy", "did", "its",
    "let", "put", "say", "she", "too", "use", "add", "ago", "air", "any", "app", "art", "ask", "bad", "bag", "bed",
    "big", "bit", "box", "buy", "car", "cat", "cut", "dog", "ear", "eat", "end", "eye", "far", "few", "fun", "got",
    "gun", "hit", "hot", "job", "key", "kid", "law", "lay", "leg", "lot", "low", "may", "mom", "off", "own", "pay",
    "run", "sea", "set", "sex", "sit", "six", "sun", "tax", "top", "try", "war", "win", "yet", "yes",

    # Common 4-letter words
    "that", "with", "have", "this", "will", "your", "from", "they", "know", "want", "been", "good", "much", "some",
    "time", "very", "when", "come", "here", "just", "like", "long", "make", "many", "over", "such", "take", "than",
    "them", "well", "were", "able", "back", "call", "came", "each", "even", "find", "give", "hand", "high", "keep",
    "last", "left", "life", "live", "look", "made", "most", "move", "must", "name", "need", "next", "only", "open",
    "part", "play", "read", "right", "said", "same", "seem", "show", "side", "tell", "turn", "used", "want", "ways",
    "week", "went", "what", "word", "work", "year", "also", "area", "away", "back", "best", "both", "came", "case",
    "city", "come", "data", "down", "each", "even", "ever", "face", "fact", "feel", "four", "free", "full", "game",
    "give", "goal", "gone", "hard", "head", "help", "home", "hope", "idea", "into", "item", "keep", "kind", "late",
    "lead", "left", "less", "line", "list", "live", "long", "look", "lose", "love", "main", "meet", "mind", "more",
    "near", "news", "nice", "note", "once", "page", "past", "plan", "poor", "real", "room", "safe", "send", "soon",
    "talk", "task", "team", "test", "text", "tool", "true", "view", "walk", "want", "wear", "what", "wide", "wild",
    "wish", "word", "yard", "yeah", "zone",

    # Common 5-letter words
    "which", "their", "would", "there", "could", "other", "after", "first", "never", "these", "think", "where", "being",
    "every", "great", "might", "shall", "still", "those", "under", "while", "about", "again", "before", "below",
    "between", "during", "place", "right", "small", "sound", "still", "three", "through", "water", "where", "write",
    "years", "above", "after", "again", "allow", "alone", "along", "among", "angry", "apply", "argue", "arise", "array",
    "aside", "avoid", "aware", "badly", "basic", "beach", "began", "begin", "being", "below", "bench", "billy", "birth",
    "black", "blind", "block", "blood", "board", "boost", "booth", "bound", "brain", "brand", "brave", "bread", "break",
    "breed", "brief", "bring", "broad", "broke", "brown", "build", "built", "chain", "chair", "chart", "chase", "cheap",
    "check", "chest", "chief", "child", "china", "chose", "civil", "claim", "class", "clean", "clear", "click", "climb",
    "clock", "close", "cloud", "coach", "coast", "count", "court", "cover", "craft", "crash", "crazy", "cream", "crime",
    "cross", "crowd", "crown", "curve", "cycle", "daily", "dance", "dated", "dealt", "death", "doubt", "draft", "drama",
    "drank", "drawn", "dream", "dress", "drill", "drink", "drive", "drove", "early", "earth", "eight", "elite", "empty",
    "enemy", "enjoy", "enter", "entry", "equal", "error", "event", "every", "exact", "exist", "extra", "faith", "false",
    "fault", "fiber", "field", "fifth", "fifty", "fight", "final", "first", "fixed", "flash", "fleet", "floor", "fluid",
    "focus", "force", "forth", "forty", "forum", "found", "frame", "frank", "fraud", "fresh", "front", "fruit", "fully",
    "funny", "giant", "given", "glass", "globe", "going", "grace", "grade", "grand", "grant", "grass", "grave", "great",
    "green", "gross", "group", "grown", "guard", "guess", "guest", "guide", "happy", "harry", "heart", "heavy", "henry",
    "horse", "hotel", "house", "human", "hurry", "image", "index", "inner", "input", "issue", "japan", "jimmy", "joint",
    "jones", "judge", "known", "label", "large", "laser", "later", "laugh", "layer", "learn", "lease", "least", "leave",
    "legal", "level", "lewis", "light", "limit", "links", "lived", "local", "logic", "loose", "lower", "lucky", "lunch",
    "lying", "magic", "major", "maker", "march", "maria", "match", "maybe", "mayor", "meant", "media", "metal", "might",
    "minor", "minus", "mixed", "model", "money", "month", "moral", "motor", "mount", "mouse", "mouth", "moved", "movie",
    "music", "needs", "never", "newly", "night", "noise", "north", "noted", "novel", "nurse", "occur", "ocean", "offer",
    "often", "order", "other", "ought", "outer", "owned", "owner", "paint", "panel", "paper", "party", "peace", "peter",
    "phase", "phone", "photo", "piano", "piece", "pilot", "pitch", "place", "plain", "plane", "plant", "plate", "point",
    "pound", "power", "press", "price", "pride", "prime", "print", "prior", "prize", "proof", "proud", "prove", "queen",
    "quick", "quiet", "quite", "radio", "raise", "range", "rapid", "ratio", "reach", "ready", "realm", "rebel", "refer",
    "relax", "reply", "rider", "ridge", "right", "rigid", "river", "robot", "roger", "roman", "rough", "round", "route",
    "royal", "rural", "scale", "scene", "scope", "score", "sense", "serve", "seven", "shall", "shape", "share", "sharp",
    "sheet", "shelf", "shell", "shift", "shine", "shirt", "shock", "shoot", "short", "shown", "sight", "simon", "since",
    "sixth", "sixty", "sized", "skill", "sleep", "slide", "small", "smart", "smile", "smith", "smoke", "snake", "snow",
    "solid", "solve", "sorry", "sound", "south", "space", "spare", "speak", "speed", "spend", "spent", "split", "spoke",
    "sport", "squad", "staff", "stage", "stake", "stand", "start", "state", "steam", "steel", "steep", "steer", "steve",
    "stick", "still", "stock", "stone", "stood", "store", "storm", "story", "strip", "stuck", "study", "stuff", "style",
    "sugar", "suite", "super", "sweet", "swift", "swing", "swiss", "table", "taken", "taste", "taxes", "teach", "terry",
    "texas", "thank", "theft", "their", "theme", "there", "these", "thick", "thing", "think", "third", "those", "three",
    "threw", "throw", "thumb", "tight", "timer", "tired", "title", "today", "token", "topic", "total", "touch", "tough",
    "tower", "track", "trade", "trail", "train", "treat", "trend", "trial", "tribe", "trick", "tried", "truck", "truly",
    "trust", "truth", "twice", "twist", "tyler", "uncle", "under", "undue", "union", "unity", "until", "upper", "upset",
    "urban", "usage", "usual", "valid", "value", "video", "virus", "visit", "vital", "voice", "waste", "watch", "water",
    "wheel", "where", "which", "while", "white", "whole", "whose", "width", "woman", "women", "world", "worry", "worse",
    "worst", "worth", "would", "write", "wrong", "wrote", "young", "youth",

    # Common 6-letter words
    "should", "around", "before", "change", "number", "people", "really", "school", "system", "though", "little",
    "nation", "public", "rather", "second", "social", "things", "almost", "always", "anyone", "called", "course",
    "during", "enough", "family", "friend", "government", "health", "however", "information", "interest", "itself",
    "letter", "member", "moment", "mother", "nature", "office", "person", "policy", "reason", "recent", "result",
    "simple", "single", "strong", "action", "amount", "animal", "appear", "artist", "attack", "august", "author",
    "beauty", "become", "better", "beyond", "bottle", "broken", "budget", "button", "camera", "cancer", "carbon",
    "career", "center", "centre", "chance", "change", "charge", "choice", "choose", "church", "circle", "client",
    "closed", "coffee", "column", "combat", "coming", "common", "create", "credit", "crisis", "custom", "damage",
    "danger", "debate", "decide", "demand", "depend", "design", "detail", "device", "direct", "doctor", "dollar",
    "domain", "double", "driver", "easily", "eating", "editor", "effect", "effort", "either", "energy", "engine",
    "enough", "entire", "escape", "europe", "evening", "events", "except", "excuse", "expect", "expert", "extend",
    "extent", "fabric", "factor", "fairly", "fallen", "family", "famous", "father", "fellow", "female", "fields",
    "figure", "finger", "finish", "firing", "flight", "flower", "flying", "follow", "forget", "formal", "format",
    "former", "fought", "fourth", "france", "french", "friday", "friend", "future", "garden", "gather", "gender",
    "german", "giving", "global", "golden", "ground", "growth", "guilty", "handle", "happen", "hardly", "header",
    "health", "height", "hidden", "holder", "honest", "hoping", "hotels", "hunter", "ignore", "impact", "income",
    "indeed", "inside", "invite", "island", "itself", "jacket", "joseph", "killed", "laptop", "launch", "lawyer",
    "leader", "league", "length", "lesson", "listen", "little", "living", "locked", "london", "longer", "looked",
    "losing", "loving", "making", "manage", "manner", "manual", "margin", "marine", "marked", "market", "martin",
    "master", "matter", "mature", "maximum", "medium", "member", "memory", "mental", "merely", "method", "middle",
    "miller", "mining", "minute", "mirror", "mobile", "modern", "modify", "moment", "monday", "monitor", "motion",
    "moving", "murder", "muscle", "nation", "native", "nature", "nearby", "nearly", "neural", "normal", "notice",
    "notion", "object", "obtain", "office", "online", "option", "orange", "origin", "output", "oxford", "packed",
    "palace", "parent", "partly", "passed", "patent", "paying", "period", "permit", "person", "phrase", "picked",
    "planet", "played", "player", "please", "plenty", "pocket", "police", "policy", "polish", "portal", "poster",
    "potato", "powder", "praise", "prayer", "pretty", "prince", "prison", "profit", "proper", "proven", "public",
    "purely", "purple", "pushed", "put", "python", "racial", "random", "rarely", "rather", "rating", "reader", "really",
    "reason", "recall", "recent", "record", "reduce", "reform", "regard", "region", "reject", "relate", "relief",
    "remain", "remote", "remove", "repair", "repeat", "replace", "report", "rescue", "resist", "resort", "result",
    "retail", "return", "reveal", "review", "reward", "riding", "rising", "robust", "rolled", "rubber", "ruling",
    "running", "safety", "salary", "sample", "saving", "saying", "scheme", "school", "screen", "script", "search",
    "season", "second", "secret", "sector", "secure", "seeing", "select", "senior", "series", "server", "settle",
    "severe", "sexual", "shadow", "shared", "sheets", "should", "showed", "shower", "signed", "silent", "silver",
    "simple", "single", "sister", "sister", "sketch", "slight", "smooth", "soccer", "social", "socket", "sodium",
    "soft", "software", "solely", "solved", "somewhat", "source", "soviet", "space", "speaking", "speech", "spirit",
    "spoken", "spread", "spring", "square", "stable", "stairs", "status", "stayed", "stolen", "stored", "strain",
    "strand", "stream", "street", "stress", "strict", "strike", "string", "stroke", "strong", "struck", "studio",
    "stupid", "submit", "sudden", "suffer", "summer", "sunday", "supply", "surely", "survey", "switch", "symbol",
    "taking", "talent", "target", "taught", "temple", "tennis", "thanks", "theory", "thirty", "thomas", "thread",
    "threat", "thrown", "ticket", "tissue", "toward", "travel", "trying", "tunnel", "turned", "twelve", "twenty",
    "unable", "unique", "united", "unless", "unlike", "update", "upload", "useful", "valley", "varied", "vast",
    "vector", "victim", "viewer", "vision", "visual", "volume", "waited", "walker", "walking", "wanted", "warning",
    "wealth", "weapon", "weekly", "weight", "wholly", "window", "winner", "winter", "wisdom", "within", "wizard",
    "wonder", "wooden", "worker", "worthy", "writer", "yellow",

    # Common 7+ letter words
    "because", "between", "company", "country", "example", "general", "government", "important", "including",
    "information", "interest", "national", "nothing", "problem", "program", "question", "service", "something",
    "special", "student", "support", "through", "together", "without", "account", "address", "another", "article",
    "because", "believe", "benefit", "business", "captain", "certain", "college", "comment", "company", "compare",
    "compete", "complex", "concept", "concern", "connect", "consent", "consist", "contact", "contain", "content",
    "contest", "context", "control", "convert", "correct", "council", "country", "crystal", "culture", "current",
    "cutting", "default", "deliver", "density", "desired", "destroy", "develop", "diamond", "digital", "discuss",
    "display", "diverse", "drawing", "driving", "dynamic", "eastern", "economy", "edition", "effects", "element",
    "emotion", "enabled", "english", "enhance", "evening", "example", "exclude", "execute", "exhibit", "express",
    "extreme", "factory", "failure", "fantasy", "fashion", "feature", "federal", "feeling", "fiction", "fifteen",
    "finance", "fishing", "foreign", "forever", "formula", "fortune", "forward", "freedom", "friends", "further",
    "gallery", "gateway", "general", "genetic", "getting", "greater", "grocery", "growing", "habitat", "habitat",
    "handful", "hanging", "happen", "heading", "healthy", "hearing", "heating", "helpful", "herself", "highway",
    "himself", "history", "holiday", "housing", "however", "hundred", "husband", "illegal", "imagine", "improve",
    "include", "initial", "insight", "install", "instant", "instead", "intense", "invited", "ireland", "italian",
    "january", "journal", "journey", "justice", "kitchen", "landing", "largely", "leading", "learned", "leather",
    "legally", "liberal", "library", "license", "limited", "linking", "listing", "looking", "machine", "magical",
    "manager", "mansion", "massive", "masters", "maximum", "meaning", "measure", "medical", "meeting", "mention",
    "message", "methods", "migrate", "million", "mineral", "minimum", "missing", "mission", "mistake", "mixture",
    "moderate", "monitor", "monthly", "morning", "mortgage", "musical", "mystery", "natural", "neither", "network",
    "neutral", "nuclear", "obesity", "obvious", "october", "offered", "officer", "opening", "operate", "opinion",
    "optimal", "options", "organic", "outdoor", "outline", "outside", "overall", "package", "painted", "parking",
    "partial", "partner", "passage", "passion", "patient", "pattern", "payment", "penalty", "perfect", "perform",
    "perhaps", "phoenix", "picture", "pioneer", "plastic", "popular", "portion", "poverty", "precise", "predict",
    "premium", "prepare", "present", "prevent", "primary", "printer", "privacy", "private", "problem", "process",
    "produce", "product", "profile", "project", "promise", "protect", "provide", "publish", "purpose", "pushing",
    "qualify", "quality", "quarter", "radical", "railway", "reality", "receipt", "receive", "recover", "reflect",
    "regular", "related", "release", "reliable", "religion", "remains", "removal", "replace", "request", "require",
    "reserve", "resolve", "respect", "respond", "restore", "results", "retired", "revenue", "reverse", "routine",
    "running", "science", "scratch", "section", "segment", "selling", "sending", "serious", "service", "session",
    "setting", "several", "sharing", "shelter", "showing", "similar", "singing", "sitting", "society", "somehow",
    "someone", "special", "squeeze", "station", "storage", "strange", "stretch", "student", "studies", "subject",
    "success", "suggest", "summary", "support", "surface", "surgery", "surplus", "survive", "suspect", "sustain",
    "teacher", "theater", "therapy", "thought", "threats", "tonight", "totally", "towards", "traffic", "trained",
    "trainer", "trouble", "typical", "unified", "uniform", "unknown", "unusual", "upgrade", "utility", "vacation",
    "variety", "various", "vehicle", "venture", "version", "victims", "village", "virtual", "visible", "waiting",
    "walking", "wanting", "warning", "weather", "website", "wedding", "weekend", "welcome", "welfare", "western",
    "whereas", "whether", "willing", "winning", "without", "working", "writing", "written", "younger"
]

# Histogram for index values of common_words
table_size = len(common_words)
histogram = [0] * table_size

for word in common_words:
    idx = HashTable().H(word, table_size)
    histogram[idx] += 1

plt.figure(figsize=(12, 6))
plt.bar(range(table_size), histogram)
plt.xlabel('Index')
plt.ylabel('Number of Words')
plt.title('Histogram of Hash Index Values for Common Words (Improved HashTable)')
plt.tight_layout()
plt.savefig("histogram_common_words_improved.png")
plt.close()
print("Histogram saved as 'histogram_common_words_improved.png'")
'''

# Test the improved hash table
if __name__ == "__main__":
    # Create an improved hash table
    ht = HashTable()

    # Test with some sample data
    test_items = [("apple", 1), ("banana", 2), ("cherry", 3), ("date", 4)]

    print("Testing improved HashTable:")
    for item in test_items:
        ht.insert(item)
        print(f"Inserted: {item}")

    # Test search
    print(f"Search 'banana': {ht.search('banana')}")

    # Test delete
    ht.delete('banana')
    print(f"After deleting 'banana': {ht.search('banana')}")

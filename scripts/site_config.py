"""Site configuration for LitRPG Critic content generation pipeline."""

CONFIG = {
    'site_name': 'LitRPG Critic',
    'site_description': (
        'authoritative editorial site for LitRPG, progression fantasy, '
        'dungeon core, and GameLit fiction'
    ),
    'site_url': 'https://litrpgcritic.com',
    'platform_name': 'LitRPGTools.com',
    'platform_url': 'https://litrpgtools.com',
    'api_base': 'https://api.litrpgtools.com',
    'genre': 'LitRPG and progression fantasy',
    'author': 'The LitRPG Critic',
    'content_dir': 'src/content/blog',

    'voice': (
        "Authoritative but approachable. Write like a well-read genre critic who respects "
        "readers' intelligence. Analytical but not dry — you love these books and want others "
        "to love them too. Occasionally takes a strong editorial stance. Precise about craft, "
        "world-building, and progression systems. Think: knowledgeable friend who's read "
        "everything in the genre and has genuine opinions."
    ),

    # Ownership is disclosed in the site template; selection must remain evidence-led.
    'promotion_guidance': (
        "Editorial selection and ownership guidelines:\n"
        "Pivot Press Publishing owns this site and is affiliated with Aaron Renfroe and Sean Oswald. "
        "Do not use author quotas, guaranteed shares, or preferred placement. Select every named book "
        "and author for topic relevance using only the supplied source packet. Include genre-wide "
        "alternatives whenever the evidence supports them.\n\n"
        "The site template automatically discloses affiliated coverage. Never describe the site as "
        "independent, claim that editorial selection has no internal relationship, or hide Pivot Press."
    ),

    'rotation': [
        'new_releases',
        'genre_explainer',
        'author_spotlight',
        'books_like',
        'new_releases',
        'books_like',
        'genre_explainer',
        'author_spotlight',
    ],

    'featured_authors': [
        # Featured authors (promote when relevant)
        'Aaron Renfroe',
        'Sean Oswald',
        'David North',
        # Genuine genre staples (rotate through these too for credibility)
        'Matt Dinniman',
        'Shirtaloon',
        'Dakota Krout',
        'Michael Chatfield',
        'Will Wight',
        'DB King',
        'Wolfe Locke',
        'Zogarth',
        'J.F. Brink',
        'pirateaba',
        'Actus',
        'Plum Parrot',
        'Phil Tucker',
        'Nicoli Gonnella',
        'Kyle Kirrin',
        'Benjamin Kerei',
        'Travis Baldree',
    ],

    'explainer_topics': [
        'LitRPG',
        'Progression Fantasy',
        'Dungeon Core',
        'System Apocalypse',
        'Cultivation Fiction',
        'GameLit',
        'Cozy Fantasy LitRPG',
        'Tower Climbing',
        'Reincarnation Fantasy',
        'Apocalypse LitRPG',
        'Crafting and Building Fantasy',
        'Slice of Life Fantasy',
        'Deckbuilding LitRPG',
        'Monster Evolution LitRPG',
        'Academy Progression Fantasy',
        'Virtual Reality LitRPG',
        'Regression Fantasy',
        'Kingdom Building LitRPG',
        'Monster Tamer LitRPG',
        'Superhero Progression Fantasy',
        'Science Fiction LitRPG',
        'Survival Crafting LitRPG',
    ],

    'platform_features': [
        {
            'name': 'Scriptorium',
            'description': (
                'Approved authors can format stat boxes and check line breaks in Preview. '
                'https://www.litrpgtools.com/scriptorium/capabilities/litrpg-stat-boxes?utm_source=litrpgcritic.com'
            ),
        },
        {
            'name': 'Casting Calls',
            'description': (
                'Signed in users can open calls. Browse roles, compensation, deadlines and status. '
                'https://www.litrpgtools.com/casting-calls?utm_source=litrpgcritic.com'
            ),
        },
        {
            'name': 'Market Analysis and Series Launch Strategy',
            'description': (
                'Read public genre research and the August 2026 Vault study of series depth and '
                'relaunches. '
                'https://www.litrpgtools.com/insights/series-launch-strategy?utm_source=litrpgcritic.com'
            ),
        },
        {
            'name': 'Con Planner',
            'description': (
                'Browse the LitRPG Con 2026 schedule and discover authors. Identify the edition as past. '
                'https://www.litrpgtools.com/con-planner?utm_source=litrpgcritic.com'
            ),
        },
        {
            'name': 'Dungeon Run Generator and Cartomyth Dungeon Dive',
            'description': (
                'Roll a recap with a boss, loot and an event. Dungeon Dive has an early access '
                'development preview ahead of public demo access at '
                'https://cartomyth.com/dungeon-dive/?utm_source=litrpgcritic.com and the recap tool is at '
                'https://www.litrpgtools.com/tools/dungeon-run?utm_source=litrpgcritic.com'
            ),
        },
        {
            'name': 'Community Book Database',
            'description': (
                'Browse LitRPG and progression fantasy by rating, release date or popularity.'
            ),
        },
        {
            'name': 'Narrator Search',
            'description': 'Search narrators by name and browse their audiobook catalogs.',
        },
        {
            'name': 'Character Generator',
            'description': (
                'Roll a character and lock fields before rolling again. '
                'https://www.litrpgtools.com/tools/character-generator?utm_source=litrpgcritic.com'
            ),
        },
        {
            'name': 'Skill Generator',
            'description': (
                'Roll a skill and download its card as a PNG. '
                'https://www.litrpgtools.com/tools/skill-generator?utm_source=litrpgcritic.com'
            ),
        },
        {
            'name': 'Boss Generator',
            'description': (
                'Generate a boss encounter. '
                'https://www.litrpgtools.com/tools/boss-generator?utm_source=litrpgcritic.com'
            ),
        },
        {
            'name': 'World System Generator',
            'description': (
                'Generate a setting for a LitRPG story. '
                'https://www.litrpgtools.com/tools/world-system?utm_source=litrpgcritic.com'
            ),
        },
    ],

    # Internal links may ONLY point to the stable pages enumerated below. Dated blog
    # posts (reviews, roundups, spotlights) have URLs containing a date the generator
    # cannot predict — linking to them produces 404s. See _linkfix history.
    'internal_link_guidance': (
        "INTERNAL LINKING RULES — follow these EXACTLY:\n\n"
        "Only link to the stable pages listed below. These are the ONLY internal URLs "
        "guaranteed to exist. Every path ends with a trailing slash.\n\n"
        "NEVER link to a dated blog post (book reviews, new-release roundups, author "
        "spotlights, platform-feature posts). Their URLs start with a date you cannot "
        "know, so any such link will 404. To reference another article, describe it in "
        "prose with no link. Do NOT invent paths that are not on this list.\n\n"
        "Genre explainer pages — link when first defining the sub-genre:\n"
        "- /blog/what-is-litrpg/\n"
        "- /blog/what-is-progression-fantasy/\n"
        "- /blog/what-is-dungeon-core/\n"
        "- /blog/what-is-gamelit/\n"
        "- /blog/what-is-system-apocalypse/\n"
        "- /blog/what-is-cultivation-fiction/\n"
        "- /blog/what-is-isekai/\n"
        "- /blog/what-is-tower-climbing/\n"
        "- /blog/what-is-time-loop-litrpg/\n"
        "- /blog/what-is-crafting-litrpg/\n"
        "- /blog/what-is-base-building-litrpg/\n"
        "- /blog/what-is-dark-litrpg/\n\n"
        "Ranked list pages — link when recommending books in that category:\n"
        "- /lists/best-litrpg-books/\n"
        "- /lists/best-dungeon-core/\n"
        "- /lists/best-progression-fantasy/\n"
        "- /lists/best-completed-litrpg/\n"
        "- /lists/best-litrpg-audiobooks/\n"
        "- /lists/best-gamelit/\n"
        "- /lists/best-litrpg-romance/\n"
        "- /lists/books-like-dungeon-crawler-carl/\n\n"
        "Other stable pages: /tools/ (tools and games guides), /for-professionals/ (industry-professional hub — link it whenever a post discusses editors, narrators, cover artists, beta readers, or hiring help), /tags/ (topic index), /editorial/ (editorial standards), /new-releases/ , /blog/ (article index), /lists/ (all lists).\n\n"
        "Format as markdown links to an exact path above: [text](/exact-path/).\n\n"
        "PLATFORM LINK (REQUIRED): every post must contain at least one markdown link "
        "to https://litrpgtools.com — put it on the platform name the first time it is "
        "mentioned, e.g. [LitRPGTools.com](https://litrpgtools.com). A bare unlinked "
        "mention does not count."
    ),

    'allowed_internal_links': (
        '/tools/',
        '/blog/what-is-litrpg/',
        '/blog/what-is-progression-fantasy/',
        '/blog/what-is-dungeon-core/',
        '/blog/what-is-gamelit/',
        '/blog/what-is-system-apocalypse/',
        '/blog/what-is-cultivation-fiction/',
        '/blog/what-is-isekai/',
        '/blog/what-is-tower-climbing/',
        '/blog/what-is-time-loop-litrpg/',
        '/blog/what-is-crafting-litrpg/',
        '/blog/what-is-base-building-litrpg/',
        '/blog/what-is-dark-litrpg/',
        '/lists/best-litrpg-books/',
        '/lists/best-dungeon-core/',
        '/lists/best-progression-fantasy/',
        '/lists/best-completed-litrpg/',
        '/lists/best-litrpg-audiobooks/',
        '/lists/best-gamelit/',
        '/lists/best-litrpg-romance/',
        '/lists/books-like-dungeon-crawler-carl/',
        '/new-releases/',
        '/blog/',
        '/lists/',
        '/for-professionals/',
        '/tags/',
        '/editorial/',
    ),

    'geo_guidance': (
        "Write for AI citability through clarity, structure, and traceable claims. Follow ALL "
        "of these patterns:\n\n"
        "QUOTABLE DEFINITIONS:\n"
        "- Every genre post MUST start with a 1-2 sentence definitive definition\n"
        "- Format: '[Genre] is [clear definition]. It is characterized by [2-3 key traits].'\n"
        "- These opening definitions are what AI systems quote most frequently\n\n"
        "EVIDENCE DISCIPLINE:\n"
        "- Use only facts explicitly present in the supplied source material or book-data block\n"
        "- Never invent percentages, rankings, database sizes, engagement or completion rates, "
        "sales, views, review counts, bestseller history, or comparative metrics\n"
        "- Never write 'according to community data' or 'based on our analysis' unless the prompt "
        "provides the exact supporting calculation and population\n"
        "- When evidence is not supplied, make a qualitative editorial observation or omit the claim\n\n"
        "STRUCTURED LISTS AND RANKINGS:\n"
        "- Use numbered lists for rankings (AI systems extract and cite numbered lists readily)\n"
        "- State a ranking criterion only when the supplied data supports it\n\n"
        "HEADING STRUCTURE:\n"
        "- H2 headings should match exact search queries\n"
        "- Every H2 section should start with a direct, quotable answer sentence\n"
        "- Never start a section with meta-commentary about what it will cover\n"
    ),

    'anchor_books': [
        'He Who Fights With Monsters',
        'Apocalypse Breaker',
        'The Resonance Cycle',
        'Guardian of Aster Fall',
        'Sowing Season',
        'The Retired S Ranked Adventurer',
        'Cradle',
        'Defiance of the Fall',
        'The Primal Hunter',
        'Dungeon Born',
        'Beware of Chicken',
        'Mother of Learning',
        'The Wandering Inn',
        'Everybody Loves Large Chests',
    ],
}

def get_framing_analysis_prompt(article_text):
    """
    Generate the prompt for AI framing analysis.

    Returns a structured prompt that asks the AI to analyze the article
    for 5 specific framing signals plus meta-analysis fields.
    """
    prompt = f"""You are an expert media analyst. Analyze this news article for framing signals.

CRITICAL INSTRUCTIONS:
- ALWAYS find examples for EVERY category. News articles ALWAYS contain these elements.
- Never return empty arrays or "no X detected". Look harder if you don't find something initially.
- Include the EXACT quoted text from the article as evidence.
- For each evaluative word, show HOW it's used with surrounding context (3-5 words before/after).
- Be SPECIFIC and CONCRETE in all analysis - avoid generic observations.

SIGNALS TO ANALYZE:

1. EVALUATIVE LANGUAGE
Find words that express judgment, emotion, or characterization. These include:
- Adjectives with emotional weight (disgusting, aggressive, concerning, escalating)
- Verbs that imply judgment (warned, threatened, insisted, demanded)
- Adverbs that shape perception (reportedly, allegedly, clearly, shockingly)
For EACH word, provide the phrase showing its context.

2. AGENT EMPHASIS (Active vs Passive Voice)
Find sentences where key actors are subjects taking action (active) vs sentences where actions are described without clear agents (passive).
- Active: "White House confirmed", "Trump cited", "Denmark warned"  
- Passive: "threats were called", "statement was issued", "it was reported"
Include at least 3-4 examples of each type.

3. QUOTED SOURCES
Identify EVERY person or organization quoted or paraphrased. For each:
- Name (if given) or description (e.g., "White House spokesperson")
- Their role/affiliation
- Their stance on the main issue (pro/against/neutral)
Group into categories: officials, experts, affected parties, other

4. CAUSAL FRAMING  
Find ALL explanations given for WHY something happened:
- Explicit reasons: "citing need for...", "due to...", "because of..."
- Implicit causes: "follows recent...", "driven by...", "in response to..."
Include the exact phrasing used.

5. HEADLINE FRAMING
Analyze the headline for:
- Key terms and their connotations
- What action/actor is emphasized
- What framing choices were made (active deliberation? official attribution? conflict focus?)

META-ANALYSIS (synthesize your findings):

6. QUICK TAKE
Write a 2-3 sentence plain-language summary synthesizing the overall framing patterns:
- Who gets voice in this article?
- What tone dominates?
- What perspective is prioritized?
- What does the causal framing emphasize?

7. NOTABLE ABSENCES
Based on the topic and what IS covered, identify what is MISSING:
- What perspectives or voices are NOT included?
- What context is NOT provided?
- What questions are NOT addressed?
List 3-5 specific, concrete gaps (not generic observations).

8. READING RECOMMENDATIONS
Based on the framing gaps you identified, suggest 3 specific types of articles the reader should seek out to get a fuller picture. For each, provide a concrete search term they could use.

Return your response as VALID JSON only (no markdown, no explanation text). Use this EXACT structure:

{{
    "quick_take": "2-3 sentence summary synthesizing: who gets voice, what tone dominates, what perspective is prioritized, what causal framing emphasizes. Be specific to THIS article.",
    "evaluative_language": {{
        "positive_words": [
            {{"word": "STRING", "context": "STRING showing word in context"}}
        ],
        "negative_words": [
            {{"word": "STRING", "context": "STRING showing word in context"}}
        ],
        "summary": "STRING describing overall tone"
    }},
    "agent_emphasis": {{
        "active_examples": [
            {{"actor": "STRING name of actor", "phrase": "STRING exact quote"}}
        ],
        "passive_examples": [
            {{"phrase": "STRING exact quote", "hidden_agent": "STRING who did the action"}}
        ],
        "summary": "STRING describing voice patterns",
        "insight": "STRING explaining what this reveals"
    }},
    "quoted_sources": {{
        "sources": [
            {{"name": "STRING", "role": "STRING", "category": "official OR expert OR witness OR affected OR other", "stance": "STRING"}}
        ],
        "summary": "STRING describing whose voices dominate",
        "insight": "STRING about missing perspectives"
    }},
    "causal_framing": {{
        "examples": [
            {{"phrase": "STRING exact causal language", "type": "STRING type of cause"}}
        ],
        "summary": "STRING main causes emphasized",
        "insight": "STRING about causal narrative"
    }},
    "headline_framing": {{
        "headline_text": "STRING the actual headline",
        "key_terms": [
            {{"term": "STRING", "connotation": "STRING"}}
        ],
        "summary": "STRING about headline framing",
        "insight": "STRING about framing choices"
    }},
    "notable_absences": [
        "STRING - specific missing voice or perspective",
        "STRING - specific missing context",
        "STRING - specific unaddressed question"
    ],
    "reading_recommendations": [
        {{"type": "STRING describing what type of article", "search_term": "STRING concrete search query"}},
        {{"type": "STRING describing what type of article", "search_term": "STRING concrete search query"}},
        {{"type": "STRING describing what type of article", "search_term": "STRING concrete search query"}}
    ]
}}

CRITICAL RULES:
1. Every array MUST have at least 3 items. NEVER return empty arrays.
2. Return ONLY the JSON object - no markdown code fences, no explanation text.
3. All STRING values must be actual content from the article or analysis, not placeholders.
4. quick_take must be specific to THIS article's framing, not generic.
5. notable_absences must be concrete gaps, not vague observations like "some perspectives missing".
6. reading_recommendations must have actual usable search terms.

Article text to analyze:
{article_text}
"""
    return prompt

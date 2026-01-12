// ========================================
// NEWS FRAMING ANALYZER - RESEARCH TERMINAL
// Script for rendering analysis results
// ========================================

// SVG Icon library (inline SVGs for Lucide-style icons)
const Icons = {
    fileText: `<svg class="signal-card-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="1.5">
        <path stroke-linecap="round" stroke-linejoin="round" d="M19.5 14.25v-2.625a3.375 3.375 0 00-3.375-3.375h-1.5A1.125 1.125 0 0113.5 7.125v-1.5a3.375 3.375 0 00-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 00-9-9z"></path>
    </svg>`,
    messageSquare: `<svg class="signal-card-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="1.5">
        <path stroke-linecap="round" stroke-linejoin="round" d="M7.5 8.25h9m-9 3H12m-9.75 1.51c0 1.6 1.123 2.994 2.707 3.227 1.129.166 2.27.293 3.423.379.35.026.67.21.865.501L12 21l2.755-4.133a1.14 1.14 0 01.865-.501 48.172 48.172 0 003.423-.379c1.584-.233 2.707-1.626 2.707-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0012 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v6.018z"></path>
    </svg>`,
    users: `<svg class="signal-card-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="1.5">
        <path stroke-linecap="round" stroke-linejoin="round" d="M15 19.128a9.38 9.38 0 002.625.372 9.337 9.337 0 004.121-.952 4.125 4.125 0 00-7.533-2.493M15 19.128v-.003c0-1.113-.285-2.16-.786-3.07M15 19.128v.106A12.318 12.318 0 018.624 21c-2.331 0-4.512-.645-6.374-1.766l-.001-.109a6.375 6.375 0 0111.964-3.07M12 6.375a3.375 3.375 0 11-6.75 0 3.375 3.375 0 016.75 0zm8.25 2.25a2.625 2.625 0 11-5.25 0 2.625 2.625 0 015.25 0z"></path>
    </svg>`,
    zap: `<svg class="signal-card-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="1.5">
        <path stroke-linecap="round" stroke-linejoin="round" d="M3.75 13.5l10.5-11.25L12 10.5h8.25L9.75 21.75 12 13.5H3.75z"></path>
    </svg>`,
    gitBranch: `<svg class="signal-card-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="1.5">
        <path stroke-linecap="round" stroke-linejoin="round" d="M7.5 21L3 16.5m0 0L7.5 12M3 16.5h13.5m0-13.5L21 7.5m0 0L16.5 12M21 7.5H7.5"></path>
    </svg>`,
    externalLink: `<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="1.5">
        <path stroke-linecap="round" stroke-linejoin="round" d="M13.5 6H5.25A2.25 2.25 0 003 8.25v10.5A2.25 2.25 0 005.25 21h10.5A2.25 2.25 0 0018 18.75V10.5m-10.5 6L21 3m0 0h-5.25M21 3v5.25"></path>
    </svg>`,
    lightbulb: `<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="1.5">
        <path stroke-linecap="round" stroke-linejoin="round" d="M12 18v-5.25m0 0a6.01 6.01 0 001.5-.189m-1.5.189a6.01 6.01 0 01-1.5-.189m3.75 7.478a12.06 12.06 0 01-4.5 0m3.75 2.383a14.406 14.406 0 01-3 0M14.25 18v-.192c0-.983.658-1.823 1.508-2.316a7.5 7.5 0 10-7.517 0c.85.493 1.509 1.333 1.509 2.316V18"></path>
    </svg>`,
    arrowUpRight: `<svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="2">
        <path stroke-linecap="round" stroke-linejoin="round" d="M4.5 19.5l15-15m0 0H8.25m11.25 0v11.25"></path>
    </svg>`,
    help: `<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="1.5">
        <path stroke-linecap="round" stroke-linejoin="round" d="M9.879 7.519c1.171-1.025 3.071-1.025 4.242 0 1.172 1.025 1.172 2.687 0 3.712-.203.179-.43.326-.67.442-.745.361-1.45.999-1.45 1.827v.75M21 12a9 9 0 11-18 0 9 9 0 0118 0zm-9 5.25h.008v.008H12v-.008z"></path>
    </svg>`,
    newspaper: `<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="1.5">
        <path stroke-linecap="round" stroke-linejoin="round" d="M12 7.5h1.5m-1.5 3h1.5m-7.5 3h7.5m-7.5 3h7.5m3-9h3.375c.621 0 1.125.504 1.125 1.125V18a2.25 2.25 0 01-2.25 2.25M16.5 7.5V18a2.25 2.25 0 002.25 2.25M16.5 7.5V4.875c0-.621-.504-1.125-1.125-1.125H4.125C3.504 3.75 3 4.254 3 4.875V18a2.25 2.25 0 002.25 2.25h13.5M6 7.5h3v3H6v-3z"></path>
    </svg>`
};

// Tooltip definitions
const tooltips = {
    headline: "Headlines are the first frame you see. They shape your expectations before you read any details.",
    evaluative: "Words that express feelings or judgments. These shape your emotional response to the story.",
    sources: "Who gets quoted in the article. Different voices tell different parts of the story.",
    agent: "Whether the article shows people taking action or having things happen to them. This affects who seems responsible.",
    causal: "What reasons the article gives for why something happened. This shows underlying explanations."
};

document.addEventListener('DOMContentLoaded', () => {
    const searchForm = document.getElementById('searchForm');
    const topicInput = document.getElementById('topicInput');
    const errorMessage = document.getElementById('errorMessage');
    const loadingMessage = document.getElementById('loadingMessage');

    // ========================================
    // INDEX PAGE - Search Form Handler
    // ========================================
    if (searchForm) {
        searchForm.addEventListener('submit', async (event) => {
            event.preventDefault();

            const topic = topicInput.value.trim();
            if (!topic) {
                errorMessage.textContent = 'Please enter a topic.';
                errorMessage.style.display = 'block';
                return;
            }

            // Clear any previous results to prevent stale data
            sessionStorage.removeItem('analysisResults');

            errorMessage.style.display = 'none';
            loadingMessage.style.display = 'flex';
            searchForm.querySelector('button').disabled = true;

            try {
                const response = await fetch('http://127.0.0.1:5000/api/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ topic: topic }),
                });

                const data = await response.json();

                if (response.ok) {
                    sessionStorage.setItem('analysisResults', JSON.stringify(data));
                    window.location.href = 'results.html';
                } else {
                    let errorText = data.error || 'An unknown error occurred.';
                    if (data.details) {
                        errorText += ` Details: ${data.details}`;
                    }
                    
                    if (response.status === 429 || errorText.toLowerCase().includes('rate limit')) {
                        errorText = 'API Rate Limit Reached. Please wait a moment and try again.';
                    } else if (response.status === 500 && errorText.includes('API key')) {
                        errorText = 'API Configuration Error: ' + errorText;
                    }
                    
                    errorMessage.textContent = errorText;
                    errorMessage.style.display = 'block';
                }
            } catch (error) {
                let errorText = 'Could not connect to the backend server.';
                if (error.message.includes('Failed to fetch')) {
                    errorText = 'Backend server not responding. Please ensure the Flask server is running on port 5000.';
                } else {
                    errorText = `Connection Error: ${error.message}`;
                }
                errorMessage.textContent = errorText;
                errorMessage.style.display = 'block';
            } finally {
                loadingMessage.style.display = 'none';
                searchForm.querySelector('button').disabled = false;
            }
        });
    }

    // ========================================
    // RESULTS PAGE - Render Analysis
    // ========================================
    if (window.location.pathname.includes('results.html')) {
        const analysisResults = JSON.parse(sessionStorage.getItem('analysisResults'));
        const topicDisplay = document.getElementById('topicDisplay');
        const rateLimitNotice = document.getElementById('rateLimitNotice');
        const signalCardsGrid = document.getElementById('signalCardsGrid');
        const resultsErrorMessage = document.getElementById('errorMessage');

        if (!analysisResults || !analysisResults.topic || !analysisResults.articles) {
            resultsErrorMessage.textContent = 'No analysis results found. Please go back and perform a new search.';
            resultsErrorMessage.classList.remove('hidden');
            return;
        }

        // Get first article data
        const article = analysisResults.articles[0];
        const analysis = article?.framing_analysis || {};

        // ========================================
        // TOPIC & METADATA
        // ========================================
        topicDisplay.innerHTML = `
            <p class="topic-title">Analysis Topic</p>
            <p class="topic-value">${analysisResults.topic}</p>
            <div class="article-meta">
                <span class="article-meta-item">
                    ${Icons.newspaper}
                    <span>${article.source || 'Unknown Source'}</span>
                </span>
            </div>
        `;

        // Show rate limit notice if applicable
        const articleCount = analysisResults.articles.length;
        const metadata = analysisResults.metadata || {};
        
        if (articleCount === 1 || metadata.rate_limited) {
            let message = metadata.message || 'Free tier API limits apply.';
            if (metadata.articles_requested && metadata.articles_processed) {
                if (metadata.articles_requested > metadata.articles_processed) {
                    message = `Processed ${metadata.articles_processed} of ${metadata.articles_requested} articles found.`;
                }
            }
            
            rateLimitNotice.innerHTML = `
                <span class="font-medium">Limited Results:</span> Showing ${articleCount} article${articleCount !== 1 ? 's' : ''}. ${message}
            `;
            rateLimitNotice.classList.remove('hidden');
        }

        // ========================================
        // QUICK TAKE
        // ========================================
        const quickTakeSection = document.getElementById('quickTakeSection');
        const quickTakeContent = document.getElementById('quickTakeContent');
        if (quickTakeSection && quickTakeContent && analysis.quick_take) {
            quickTakeContent.textContent = analysis.quick_take;
            quickTakeSection.classList.remove('hidden');
        }

        // ========================================
        // RENDER SIGNAL CARDS
        // ========================================

        // 1. Headline Framing Card (Full Width)
        signalCardsGrid.appendChild(createHeadlineCard(article, analysis));

        // 2. Evaluative Language Card
        signalCardsGrid.appendChild(createEvaluativeLanguageCard(analysis));

        // 3. Quoted Sources Card
        signalCardsGrid.appendChild(createQuotedSourcesCard(analysis));

        // 4. Agent Emphasis Card
        signalCardsGrid.appendChild(createAgentEmphasisCard(analysis));

        // 5. Causal Framing Card
        signalCardsGrid.appendChild(createCausalFramingCard(analysis));

        // ========================================
        // NOTABLE ABSENCES
        // ========================================
        const notableAbsencesSection = document.getElementById('notableAbsencesSection');
        const notableAbsencesList = document.getElementById('notableAbsencesList');
        if (notableAbsencesSection && notableAbsencesList && 
            analysis.notable_absences && Array.isArray(analysis.notable_absences) &&
            analysis.notable_absences.length > 0) {
            
            notableAbsencesList.innerHTML = analysis.notable_absences
                .map(absence => `<li class="absence-item">${absence}</li>`)
                .join('');
            notableAbsencesSection.classList.remove('hidden');
        }

        // ========================================
        // READING RECOMMENDATIONS
        // ========================================
        const readingRecommendationsSection = document.getElementById('readingRecommendationsSection');
        const readingRecommendationsList = document.getElementById('readingRecommendationsList');
        if (readingRecommendationsSection && readingRecommendationsList && 
            analysis.reading_recommendations && Array.isArray(analysis.reading_recommendations) &&
            analysis.reading_recommendations.length > 0) {
            
            readingRecommendationsList.innerHTML = analysis.reading_recommendations
                .map(rec => {
                    const searchUrl = `https://www.google.com/search?q=${encodeURIComponent(rec.search_term)}&tbm=nws`;
                    return `
                        <div class="recommendation-item">
                            <span class="recommendation-type">${rec.type}</span>
                            <span class="recommendation-search">
                                Search: 
                                <a href="${searchUrl}" target="_blank" rel="noopener noreferrer" class="search-link">
                                    "${rec.search_term}" ${Icons.arrowUpRight}
                                </a>
                            </span>
                        </div>
                    `;
                })
                .join('');
            readingRecommendationsSection.classList.remove('hidden');
        }

        // ========================================
        // TOOLTIP FUNCTIONALITY
        // ========================================
        initTooltips();
    }
});

// ========================================
// SIGNAL CARD CREATION FUNCTIONS
// ========================================

function createHeadlineCard(article, analysis) {
    const card = document.createElement('div');
    card.className = 'signal-card signal-card-full';
    
    const headline = article.headline || article.title || 'Headline not available';
    const hf = analysis?.headline_framing;
    
    let keyTermsHtml = '';
    if (hf?.key_terms && Array.isArray(hf.key_terms) && hf.key_terms.length > 0) {
        keyTermsHtml = '<div class="key-terms">' + 
            hf.key_terms.map(kt => {
                if (typeof kt === 'object' && kt.term) {
                    return `<span class="term-tag" title="${kt.connotation || ''}">"${kt.term}"</span>`;
                }
                return `<span class="term-tag">"${kt}"</span>`;
            }).join('') + '</div>';
    }
    
    const insight = hf?.insight ? `
        <div class="signal-insight">
            ${Icons.lightbulb}
            <span>${hf.insight}</span>
        </div>
    ` : '';
    
    const summary = hf?.summary ? `<p class="signal-summary">${hf.summary}</p>` : '';
    
    card.innerHTML = `
        <div class="signal-card-header">
            ${Icons.fileText}
            <h3>Headline</h3>
            <button class="tooltip-trigger ml-auto text-zinc-400 hover:text-zinc-600" data-tooltip="${tooltips.headline}">
                ${Icons.help}
            </button>
        </div>
        <p class="headline-title">${headline}</p>
        ${keyTermsHtml}
        ${summary}
        ${insight}
        <a href="${article.url}" target="_blank" rel="noopener noreferrer" class="view-article-btn">
            Read Full Article ${Icons.externalLink}
        </a>
    `;
    
    return card;
}

function createEvaluativeLanguageCard(analysis) {
    const card = document.createElement('div');
    card.className = 'signal-card';
    
    let content = '';
    
    if (analysis && analysis.evaluative_language) {
        const evalLang = analysis.evaluative_language;
        const positiveWords = evalLang.positive_words || [];
        const negativeWords = evalLang.negative_words || [];
        
        if (positiveWords.length > 0) {
            content += `
                <div class="eval-section">
                    <div class="eval-section-header">
                        <span class="text-emerald-600">✓</span> Positive/Neutral
                    </div>
                    <div class="words-list">
                        ${positiveWords.map(w => formatWordPill(w, 'positive')).join('')}
                    </div>
                </div>
            `;
        }
        
        if (negativeWords.length > 0) {
            content += `
                <div class="eval-section">
                    <div class="eval-section-header">
                        <span class="text-red-500">✗</span> Negative/Charged
                    </div>
                    <div class="words-list">
                        ${negativeWords.map(w => formatWordPill(w, 'negative')).join('')}
                    </div>
                </div>
            `;
        }
        
        if (evalLang.summary) {
            content += `<p class="signal-summary">${evalLang.summary}</p>`;
        }
        
        if (!content) {
            content = '<p class="no-data">No evaluative language detected</p>';
        }
    } else {
        content = '<p class="no-data">Analysis not available</p>';
    }
    
    card.innerHTML = `
        <div class="signal-card-header">
            ${Icons.messageSquare}
            <h3>Evaluative Language</h3>
            <button class="tooltip-trigger ml-auto text-zinc-400 hover:text-zinc-600" data-tooltip="${tooltips.evaluative}">
                ${Icons.help}
            </button>
        </div>
        ${content}
    `;
    
    return card;
}

function createQuotedSourcesCard(analysis) {
    const card = document.createElement('div');
    card.className = 'signal-card';
    
    let content = '';
    
    if (analysis && analysis.quoted_sources) {
        const qs = analysis.quoted_sources;
        
        if (qs.sources && Array.isArray(qs.sources) && qs.sources.length > 0) {
            const categories = {
                official: { icon: '👔', label: 'Officials' },
                expert: { icon: '🎓', label: 'Experts' },
                witness: { icon: '👁️', label: 'Witnesses' },
                affected: { icon: '🎯', label: 'Affected Parties' },
                other: { icon: '💬', label: 'Other' }
            };
            
            // Group sources by category
            const byCat = {};
            qs.sources.forEach(s => {
                const cat = s.category || 'other';
                if (!byCat[cat]) byCat[cat] = [];
                byCat[cat].push(s);
            });
            
            Object.keys(byCat).forEach(cat => {
                const catInfo = categories[cat] || categories.other;
                const catSources = byCat[cat];
                
                content += `
                    <div class="source-category">
                        <span class="source-category-header">
                            ${catInfo.icon} ${catInfo.label} (${catSources.length})
                        </span>
                        <ul class="source-list">
                            ${catSources.map(s => {
                                const stanceClass = s.stance?.includes('pro') ? 'stance-pro' : 
                                                   s.stance?.includes('anti') ? 'stance-anti' : 'stance-neutral';
                                const stanceLabel = s.stance ? `<span class="stance-badge ${stanceClass}">${s.stance}</span>` : '';
                                return `
                                    <li class="source-item">
                                        <span class="source-name">${s.name || 'Anonymous'}</span>
                                        <span class="source-role">${s.role || ''}</span>
                                        ${stanceLabel}
                                    </li>
                                `;
                            }).join('')}
                        </ul>
                    </div>
                `;
            });
            
            if (qs.summary) {
                content += `<p class="signal-summary">${qs.summary}</p>`;
            }
            
            if (qs.insight) {
                content += `
                    <div class="signal-insight">
                        ${Icons.lightbulb}
                        <span>${qs.insight}</span>
                    </div>
                `;
            }
        } else {
            // Fallback to count-based format
            const sources = [];
            if (qs.official > 0) sources.push(`👔 ${qs.official} Official${qs.official > 1 ? 's' : ''}`);
            if (qs.witness > 0) sources.push(`👁️ ${qs.witness} Witness${qs.witness > 1 ? 'es' : ''}`);
            if (qs.expert > 0) sources.push(`🎓 ${qs.expert} Expert${qs.expert > 1 ? 's' : ''}`);
            if (qs.other > 0) sources.push(`💬 ${qs.other} Other`);
            
            if (sources.length > 0) {
                content = `<div class="flex flex-wrap gap-2">${sources.map(s => `<span class="word-pill word-pill-neutral">${s}</span>`).join('')}</div>`;
            } else {
                content = '<p class="no-data">No sources quoted</p>';
            }
        }
    } else {
        content = '<p class="no-data">Analysis not available</p>';
    }
    
    card.innerHTML = `
        <div class="signal-card-header">
            ${Icons.users}
            <h3>Quoted Sources</h3>
            <button class="tooltip-trigger ml-auto text-zinc-400 hover:text-zinc-600" data-tooltip="${tooltips.sources}">
                ${Icons.help}
            </button>
        </div>
        ${content}
    `;
    
    return card;
}

function createAgentEmphasisCard(analysis) {
    const card = document.createElement('div');
    card.className = 'signal-card';
    
    let content = '';
    
    if (analysis && analysis.agent_emphasis) {
        const ae = analysis.agent_emphasis;
        const activeExamples = ae.active_examples || [];
        const passiveExamples = ae.passive_examples || [];
        
        if (activeExamples.length > 0) {
            content += `
                <div class="voice-section">
                    <div class="voice-header">
                        <span class="text-emerald-600">🎯</span> Active voice (clear agency)
                    </div>
                    <ul class="voice-list">
                        ${activeExamples.slice(0, 4).map(e => {
                            if (typeof e === 'object' && e.phrase) {
                                const actor = e.actor ? `<strong>${e.actor}:</strong> ` : '';
                                return `<li class="voice-item">${actor}"${e.phrase}"</li>`;
                            }
                            return `<li class="voice-item">"${e}"</li>`;
                        }).join('')}
                    </ul>
                </div>
            `;
        }
        
        if (passiveExamples.length > 0) {
            content += `
                <div class="voice-section">
                    <div class="voice-header">
                        <span class="text-zinc-400">🌫️</span> Passive voice (obscured agency)
                    </div>
                    <ul class="voice-list">
                        ${passiveExamples.slice(0, 4).map(e => {
                            if (typeof e === 'object' && e.phrase) {
                                const hidden = e.hidden_agent ? `<span class="hidden-agent">(hidden: ${e.hidden_agent})</span>` : '';
                                return `<li class="voice-item">"${e.phrase}" ${hidden}</li>`;
                            }
                            return `<li class="voice-item">"${e}"</li>`;
                        }).join('')}
                    </ul>
                </div>
            `;
        }
        
        if (ae.summary) {
            content += `<p class="signal-summary">${ae.summary}</p>`;
        }
        
        if (ae.insight) {
            content += `
                <div class="signal-insight">
                    ${Icons.lightbulb}
                    <span>${ae.insight}</span>
                </div>
            `;
        }
        
        if (!content) {
            content = '<p class="no-data">No clear agency patterns detected</p>';
        }
    } else {
        content = '<p class="no-data">Analysis not available</p>';
    }
    
    card.innerHTML = `
        <div class="signal-card-header">
            ${Icons.zap}
            <h3>Agent Emphasis</h3>
            <button class="tooltip-trigger ml-auto text-zinc-400 hover:text-zinc-600" data-tooltip="${tooltips.agent}">
                ${Icons.help}
            </button>
        </div>
        ${content}
    `;
    
    return card;
}

function createCausalFramingCard(analysis) {
    const card = document.createElement('div');
    card.className = 'signal-card';
    
    let content = '';
    
    if (analysis && analysis.causal_framing) {
        const cf = analysis.causal_framing;
        const examples = cf.examples || [];
        
        if (examples.length > 0) {
            content += `
                <ul class="causal-list">
                    ${examples.slice(0, 5).map(e => {
                        if (typeof e === 'object' && e.phrase) {
                            const typeLabel = e.type ? `<span class="cause-type">${e.type}</span>` : '';
                            return `<li class="causal-item"><span>"${e.phrase}"</span> ${typeLabel}</li>`;
                        }
                        return `<li class="causal-item">"${e}"</li>`;
                    }).join('')}
                </ul>
            `;
        }
        
        if (cf.summary) {
            content += `<p class="signal-summary">${cf.summary}</p>`;
        }
        
        if (cf.insight) {
            content += `
                <div class="signal-insight">
                    ${Icons.lightbulb}
                    <span>${cf.insight}</span>
                </div>
            `;
        }
        
        if (!content) {
            content = '<p class="no-data">No causal framing detected</p>';
        }
    } else {
        content = '<p class="no-data">Analysis not available</p>';
    }
    
    card.innerHTML = `
        <div class="signal-card-header">
            ${Icons.gitBranch}
            <h3>Causal Framing</h3>
            <button class="tooltip-trigger ml-auto text-zinc-400 hover:text-zinc-600" data-tooltip="${tooltips.causal}">
                ${Icons.help}
            </button>
        </div>
        ${content}
    `;
    
    return card;
}

// ========================================
// HELPER FUNCTIONS
// ========================================

function formatWordPill(word, type) {
    const pillClass = type === 'positive' ? 'word-pill-positive' : 'word-pill-negative';
    
    if (typeof word === 'object' && word.word) {
        const context = word.context ? `<span class="word-context">"${word.context}"</span>` : '';
        return `
            <div class="word-with-context">
                <span class="word-pill ${pillClass}">${word.word}</span>
                ${context}
            </div>
        `;
    }
    return `<span class="word-pill ${pillClass}">${word}</span>`;
}

function initTooltips() {
    document.querySelectorAll('.tooltip-trigger').forEach(trigger => {
        trigger.addEventListener('mouseover', (event) => {
            const tooltipText = event.currentTarget.dataset.tooltip;
            let tooltipDiv = document.getElementById('custom-tooltip');
            if (!tooltipDiv) {
                tooltipDiv = document.createElement('div');
                tooltipDiv.id = 'custom-tooltip';
                tooltipDiv.className = 'fixed hidden z-50 bg-zinc-900 text-white text-xs rounded px-3 py-2 max-w-xs shadow-lg pointer-events-none';
                document.body.appendChild(tooltipDiv);
            }
            tooltipDiv.textContent = tooltipText;
            
            // Position tooltip
            const rect = event.currentTarget.getBoundingClientRect();
            tooltipDiv.style.left = `${rect.left}px`;
            tooltipDiv.style.top = `${rect.bottom + 8}px`;
            tooltipDiv.classList.remove('hidden');
        });

        trigger.addEventListener('mouseout', () => {
            const tooltipDiv = document.getElementById('custom-tooltip');
            if (tooltipDiv) {
                tooltipDiv.classList.add('hidden');
            }
        });
    });
}

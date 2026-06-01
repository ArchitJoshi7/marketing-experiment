const $ = id => document.getElementById(id)

async function runExperiment() {
    const product = $('product').value
    const audience = $('audience').value
    const goal = $('goal').value
    const channel = $('channel').value

    $('status').textContent = 'Running experiment...'
    $('run').disabled = true

    try {
        const res = await fetch('/api/experiment', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                product,
                audience,
                goal,
                channel
            })
        })

        const data = await res.json()

        if (res.ok) {
            renderPlanner(data.planner)
            renderDesigner(data.designer)
            renderReviewer(data.reviewer)
            renderAdvisor(data.advisor)

            $('status').textContent = 'Experiment generated successfully.'
        } else {
            $('status').textContent =
                'Error: ' + (data.error || 'Unknown error')
        }
    } catch (err) {
        $('status').textContent = 'Request failed: ' + err
    } finally {
        $('run').disabled = false
    }
}

function renderPlanner(p) {
    const c = $('planner-content')
    c.innerHTML = ''

    if (!p) return

    c.appendChild(sectionItem('Objective', p.objective))
    c.appendChild(sectionItem('Hypothesis', p.hypothesis))
    c.appendChild(sectionItem('Primary Variable', p.primary_variable))

    if (p.reasoning) {
        c.appendChild(sectionItem('Reasoning', p.reasoning))
    }
}

function renderDesigner(d) {
    const c = $('designer-content')
    c.innerHTML = ''

    if (!d) return

    c.appendChild(sectionItem('Control (Baseline)', d.control_version))
    c.appendChild(sectionItem('Variant (Treatment)', d.variant_version))
    c.appendChild(sectionItem('Primary KPI', d.success_metric))

    if (
        Array.isArray(d.secondary_metrics) &&
        d.secondary_metrics.length
    ) {
        c.appendChild(
            sectionItem(
                'Secondary Metrics',
                d.secondary_metrics.join(', ')
            )
        )
    }
}

function renderReviewer(r) {
    const c = $('reviewer-content')
    c.innerHTML = ''

    if (!r) return

    if (r.risks && r.risks.length) {
        c.appendChild(listSection('Risks', r.risks))
    }

    if (r.biases && r.biases.length) {
        c.appendChild(listSection('Potential Biases', r.biases))
    }

    if (r.recommendations && r.recommendations.length) {
        c.appendChild(
            listSection(
                'Recommendations',
                r.recommendations
            )
        )
    }
}

function renderAdvisor(a) {
    const c = $('advisor-content')
    c.innerHTML = ''

    if (!a) return

    const metricsRow = document.createElement('div')
    metricsRow.className = 'metrics-row'

    metricsRow.appendChild(metricCard('Priority', a.priority))
    metricsRow.appendChild(
        metricCard('Impact', a.expected_impact)
    )
    metricsRow.appendChild(
        metricCard('Duration', a.suggested_duration)
    )

    c.appendChild(metricsRow)

    c.appendChild(
        sectionItem(
            'Sample Size Guidance',
            a.sample_size_guidance
        )
    )

    c.appendChild(
        sectionItem(
            'Final Recommendation',
            a.final_recommendation
        )
    )
}

function sectionItem(label, value) {
    const wrapper = document.createElement('div')
    wrapper.className = 'result-item'

    const title = document.createElement('div')
    title.className = 'result-label'
    title.textContent = label

    const content = document.createElement('div')
    content.className = 'result-value'
    content.textContent = value || ''

    wrapper.appendChild(title)
    wrapper.appendChild(content)

    return wrapper
}

function listSection(title, items) {
    const wrapper = document.createElement('div')
    wrapper.className = 'result-item'

    const heading = document.createElement('div')
    heading.className = 'result-label'
    heading.textContent = title

    const ul = document.createElement('ul')
    ul.className = 'risk-list'

    items.forEach(item => {
        const li = document.createElement('li')
        li.textContent = item
        ul.appendChild(li)
    })

    wrapper.appendChild(heading)
    wrapper.appendChild(ul)

    return wrapper
}

function metricCard(label, value) {
    const card = document.createElement('div')
    card.className = 'metric-card'

    const title = document.createElement('div')
    title.className = 'metric-label'
    title.textContent = label

    const content = document.createElement('div')
    content.className = 'metric-value'
    content.textContent = value || '-'

    card.appendChild(title)
    card.appendChild(content)

    return card
}

document
    .getElementById('run')
    .addEventListener('click', runExperiment)
# Contributing Guidelines

Thank you for contributing to **Computer Networks — Zero to Advanced**! This document outlines the standards and processes for maintaining textbook-quality content.

---

## 📖 Writing Standards

### Content Quality
- **Zero assumptions**: Explain every concept from first principles
- **Historical context**: Why was this protocol/technology developed?
- **Real-world analogies**: Ground abstract concepts in intuitive comparisons
- **Packet-level thinking**: Show what happens to data at each layer
- **Security-first**: Include security implications for every topic
- **Technical accuracy**: Verify against RFCs and official standards

### Structure Requirements
Every major topic **must** follow this 16-section structure:

1. **Introduction** — What is it?
2. **Historical Background** — Why was it developed?
3. **Problem** — What problem does it solve?
4. **Intuition** — Real-world analogies
5. **Fundamentals** — Prerequisites
6. **Technical Explanation** — How it works
7. **Internal Working** — Behind the scenes
8. **Architecture** — Components & relationships
9. **Mermaid Diagrams** — Visual process flows
10. **Practical Examples** — Realistic scenarios
11. **Packet-Level Explanation** — Data transformation
12. **Protocol Details** — Standards & specifications
13. **Edge Cases** — Unusual situations
14. **Common Misconceptions** — Correcting assumptions
15. **Security Implications** — Relevant concerns
16. **Further Reading** — Authoritative references

> **Note**: Not every subsection applies to trivial topics. Use appropriate depth.

### Writing Style
- **Simple English** with technical precision
- **Define terminology** when first introduced
- **Active voice** preferred
- **Present tense** for current behavior
- **Past tense** for historical context
- **Cross-reference** related topics using relative links

---

## 🎨 Diagram Standards

### Mermaid.js Requirements
- All diagrams **must** use valid Mermaid syntax
- Test rendering at [mermaid.live](https://mermaid.live/) before committing
- Include meaningful labels and explanations
- Use appropriate diagram types:
  - **Sequence diagrams** — Protocol flows, handshakes
  - **Flowcharts** — Decision processes, algorithms
  - **Architecture diagrams** — Component relationships
  - **State diagrams** — Protocol state machines
  - **Class diagrams** — Header structures

### Diagram Template
```mermaid
sequenceDiagram
    participant A as Component A
    participant B as Component B
    A->>B: Message (details)
    Note over A,B: Explanation
    B->>A: Response (details)
```

---

## 📚 RFC & Standards Citation

### Required Format
```markdown
[RFC 791 - Internet Protocol](https://www.rfc-editor.org/rfc/rfc791)
- **Status**: Standard
- **Relevant Sections**: §3.1 (Header Format), §3.2 (Fragmentation)
- **Why It Matters**: Defines IPv4 packet structure and addressing
```

### Verification Checklist
- [ ] RFC number is correct
- [ ] Link points to official RFC Editor page
- [ ] Section references are accurate
- [ ] Status noted (Standard, Proposed Standard, Obsolete, etc.)
- [ ] Distinction made between historical vs. current specifications

---

## 🔗 Cross-Reference Standards

### Internal Links (Relative)
```markdown
[TCP Three-Way Handshake](../07-transport-layer/tcp/README.md#three-way-handshake)
[IPv4 Header Fields](../05-network-layer/ipv4/README.md#header-structure)
[OSI Model Overview](../02-network-models/README.md#osi-reference-model)
```

### Anchor Links
```markdown
## Header Structure {#header-structure}
```

### External Links
```markdown
[IEEE 802.3 Ethernet Standard](https://standards.ieee.org/ieee/802.3/)
[IANA Port Assignments](https://www.iana.org/assignments/service-names-port-numbers/)
```

---

## 📝 File Organization

### Module Structure
```
module-name/
├── README.md              # Module overview + TOC
├── topic-name/
│   ├── README.md          # Main topic content
│   ├── diagrams/          # Topic-specific diagrams
│   └── examples/          # Packet captures, configs
└── references.md          # Module-specific RFCs
```

### Naming Conventions
- **Directories**: `kebab-case` (e.g., `tcp-congestion-control`)
- **Files**: `README.md` for main content, `kebab-case.md` for supplements
- **Anchors**: `kebab-case` (e.g., `#three-way-handshake`)

---

## ✅ Pre-Commit Checklist

Before submitting a PR, verify:

- [ ] Technical accuracy against RFCs/standards
- [ ] All Mermaid diagrams render correctly
- [ ] Internal cross-references work
- [ ] Terminology consistent with [GLOSSARY.md](GLOSSARY.md)
- [ ] No duplicate explanations across modules
- [ ] Packet structures include field sizes and purposes
- [ ] Outdated specifications clearly marked
- [ ] Explanations understandable to beginners
- [ ] ROADMAP.md updated with progress
- [ ] CHANGELOG.md entry added

---

## 🔄 Review Process

1. **Automated checks**: Mermaid syntax, link validation
2. **Technical review**: Protocol accuracy, RFC alignment
3. **Pedagogical review**: Clarity, analogy quality, progression
4. **Style review**: Formatting, terminology, cross-references

---

## 📋 Contribution Types

| Type | Description | Review Depth |
|------|-------------|--------------|
| **New Topic** | Add missing syllabus topic | Full |
| **Expansion** | Deepen existing explanation | Medium |
| **Correction** | Fix technical inaccuracy | High |
| **Diagram** | Add/improve Mermaid diagram | Medium |
| **Reference** | Add RFC/standard citation | Light |
| **Formatting** | Improve structure, links | Light |
| **Translation** | Add language variant | Medium |

---

## 🐛 Reporting Issues

Use GitHub Issues for:
- Technical inaccuracies (cite RFC/section)
- Missing topics from syllabus
- Broken cross-references
- Diagram rendering problems
- Pedagogical concerns

---

## 📜 Code of Conduct

- Be respectful and constructive
- Focus on technical merit
- Cite sources for disagreements
- Welcome newcomers
- No gatekeeping — this is for learners

---

## 📞 Questions?

Open a [GitHub Discussion](https://github.com/pinak/computer-networks-from-zero-to-advanced/discussions) or [Issue](https://github.com/pinak/computer-networks-from-zero-to-advanced/issues).

---

<div align="center">

**[⬆ Back to Top](#contributing-guidelines)** | **[📖 Start Contributing](00-introduction/README.md)** | **[📋 View Roadmap](ROADMAP.md)**

</div>
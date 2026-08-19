import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="SkillSphere AI",
    page_icon="✨",
    layout="wide"
)

html = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
*{
    box-sizing:border-box;
    margin:0;
    padding:0;
}

body{
    font-family:Arial, Helvetica, sans-serif;
    background:
        radial-gradient(circle at 5% 10%, #ffd9ec 0%, transparent 25%),
        radial-gradient(circle at 95% 10%, #d9e3ff 0%, transparent 27%),
        radial-gradient(circle at 50% 100%, #e9dcff 0%, transparent 30%),
        linear-gradient(135deg,#fff7fb,#f6f1ff,#eef4ff);
    color:#372351;
    min-height:100vh;
    overflow-x:hidden;
}

.container{
    width:min(1180px,94%);
    margin:auto;
    padding:30px 0 70px;
    position:relative;
    z-index:2;
}

/* =========================
   NATURE
========================= */

.nature{
    position:fixed;
    z-index:0;
    pointer-events:none;
}

.flower{
    font-size:45px;
    animation:floatFlower 6s ease-in-out infinite;
}

.leaf{
    font-size:48px;
    opacity:.7;
    animation:swayLeaf 7s ease-in-out infinite;
}

.butterfly{
    font-size:28px;
    animation:flyButterfly 10s ease-in-out infinite;
}

.f1{
    left:1.5%;
    top:25%;
}

.f2{
    right:2%;
    top:35%;
    animation-delay:2s;
}

.f3{
    left:4%;
    bottom:13%;
    animation-delay:1s;
}

.f4{
    right:5%;
    bottom:10%;
    animation-delay:3s;
}

.l1{
    left:10%;
    top:7%;
}

.l2{
    right:8%;
    top:18%;
    animation-delay:2s;
}

.b1{
    left:13%;
    top:30%;
}

.b2{
    right:14%;
    top:65%;
    animation-delay:4s;
}

@keyframes floatFlower{
    0%,100%{
        transform:translateY(0) rotate(-5deg);
    }
    50%{
        transform:translateY(-18px) rotate(6deg);
    }
}

@keyframes swayLeaf{
    0%,100%{
        transform:rotate(-8deg);
    }
    50%{
        transform:rotate(8deg);
    }
}

@keyframes flyButterfly{
    0%,100%{
        transform:translate(0,0);
    }
    25%{
        transform:translate(50px,-30px);
    }
    50%{
        transform:translate(10px,35px);
    }
    75%{
        transform:translate(-45px,-20px);
    }
}

/* =========================
   NAVBAR
========================= */

.navbar{
    background:rgba(255,255,255,.84);
    backdrop-filter:blur(18px);
    border-radius:28px;
    padding:18px 24px;
    display:flex;
    align-items:center;
    justify-content:space-between;
    gap:20px;
    box-shadow:0 18px 50px rgba(75,45,110,.12);
    border:1px solid rgba(255,255,255,.95);
    position:relative;
    z-index:5;
}

.logo{
    font-family:Georgia,serif;
    font-size:31px;
    font-weight:700;
    color:#39235e;
}

.logo span{
    color:#8052dd;
}

.logo-sub{
    margin-top:5px;
    color:#8c789e;
    font-size:10px;
    letter-spacing:3px;
    font-weight:bold;
}

.nav-buttons{
    display:flex;
    gap:10px;
}

.nav-btn{
    border:none;
    background:transparent;
    color:#5b4774;
    padding:12px 19px;
    border-radius:17px;
    cursor:pointer;
    font-size:15px;
    font-weight:700;
    transition:.25s;
}

.nav-btn:hover,
.nav-btn.active{
    background:linear-gradient(135deg,#7540c7,#8d5ce4);
    color:white;
    box-shadow:0 10px 25px rgba(105,60,185,.25);
}

/* =========================
   PAGES
========================= */

.page{
    display:none;
}

.page.active{
    display:block;
}

/* =========================
   HERO
========================= */

.hero{
    margin-top:30px;
    min-height:570px;
    padding:75px;
    border-radius:42px;
    color:white;
    position:relative;
    overflow:hidden;
    background:
        radial-gradient(circle at 85% 18%,rgba(255,255,255,.20),transparent 20%),
        linear-gradient(135deg,#55279d,#7d45d0,#657be7);
    box-shadow:0 35px 90px rgba(80,40,140,.28);
}

.hero:before{
    content:"";
    position:absolute;
    width:450px;
    height:450px;
    right:-150px;
    top:-190px;
    border-radius:50%;
    background:rgba(255,255,255,.08);
}

.hero-content{
    position:relative;
    z-index:3;
    max-width:820px;
}

.badge{
    display:inline-block;
    padding:11px 20px;
    border-radius:50px;
    border:1px solid rgba(255,255,255,.35);
    background:rgba(255,255,255,.12);
    font-size:12px;
    font-weight:700;
    letter-spacing:2px;
}

.hero h1{
    font-family:Georgia,serif;
    font-size:78px;
    line-height:.98;
    letter-spacing:-3px;
    margin:28px 0 22px;
}

.hero h1 span{
    color:#ffd8ec;
}

.hero p{
    font-size:19px;
    line-height:1.8;
    color:rgba(255,255,255,.92);
    max-width:760px;
}

.hero-flower{
    position:absolute;
    right:8%;
    bottom:8%;
    font-size:100px;
    z-index:3;
    animation:floatFlower 5s ease-in-out infinite;
}

.hero-flower-small{
    position:absolute;
    right:23%;
    top:16%;
    font-size:50px;
    animation:floatFlower 4s ease-in-out infinite reverse;
}

.hero-actions{
    margin-top:30px;
    display:flex;
    gap:14px;
}

.primary-btn,
.secondary-btn{
    padding:16px 26px;
    border-radius:17px;
    font-size:16px;
    font-weight:800;
    cursor:pointer;
    transition:.25s;
}

.primary-btn{
    border:none;
    background:white;
    color:#6538a8;
    box-shadow:0 15px 30px rgba(35,10,60,.22);
}

.primary-btn:hover{
    transform:translateY(-4px) scale(1.02);
}

.secondary-btn{
    border:1px solid rgba(255,255,255,.35);
    background:rgba(255,255,255,.08);
    color:white;
}

.secondary-btn:hover{
    background:rgba(255,255,255,.16);
}

/* =========================
   SECTION
========================= */

.title{
    font-family:Georgia,serif;
    font-size:42px;
    margin:58px 0 10px;
    color:#3a245e;
}

.subtitle{
    color:#7b6d8b;
    margin-bottom:25px;
}

/* =========================
   CARDS
========================= */

.cards{
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:20px;
}

.card{
    min-height:210px;
    padding:28px;
    border-radius:27px;
    background:rgba(255,255,255,.80);
    backdrop-filter:blur(14px);
    border:1px solid rgba(255,255,255,.95);
    box-shadow:0 18px 45px rgba(80,47,120,.10);
    transition:.3s;
}

.card:hover{
    transform:translateY(-8px);
    box-shadow:0 28px 60px rgba(80,47,120,.17);
}

.card-icon{
    font-size:38px;
    margin-bottom:15px;
}

.card h3{
    font-family:Georgia,serif;
    font-size:23px;
    color:#46296a;
    margin-bottom:10px;
}

.card p{
    color:#766983;
    line-height:1.65;
}

/* =========================
   QUOTES
========================= */

.quotes{
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:18px;
    margin-top:25px;
}

.quote{
    padding:25px;
    border-radius:24px;
    background:rgba(255,255,255,.75);
    box-shadow:0 15px 35px rgba(80,47,120,.08);
    font-family:Georgia,serif;
    font-style:italic;
    line-height:1.6;
    color:#6e5d7e;
}

/* =========================
   CREATE
========================= */

.create-box{
    margin-top:28px;
    padding:42px;
    border-radius:34px;
    background:rgba(255,255,255,.88);
    border:1px solid rgba(255,255,255,.95);
    box-shadow:0 25px 65px rgba(76,46,110,.13);
}

.create-label{
    font-size:20px;
    font-weight:700;
    color:#4c316c;
    margin-bottom:10px;
}

.create-hint{
    color:#82738f;
    line-height:1.7;
    margin-bottom:20px;
}

textarea{
    width:100%;
    min-height:300px;
    resize:vertical;
    border:1px solid #e3d6ed;
    border-radius:20px;
    padding:19px;
    font-family:Arial,sans-serif;
    font-size:16px;
    line-height:1.65;
    outline:none;
    background:white;
    color:#392c48;
}

textarea:focus{
    border-color:#8754dc;
    box-shadow:0 0 0 4px rgba(135,84,220,.10);
}

.generate-btn{
    margin-top:20px;
    border:none;
    padding:16px 28px;
    border-radius:17px;
    background:linear-gradient(135deg,#7040c2,#8b59e3);
    color:white;
    font-size:16px;
    font-weight:800;
    cursor:pointer;
    box-shadow:0 14px 30px rgba(105,60,185,.25);
}

.generate-btn:hover{
    transform:translateY(-3px);
}

/* =========================
   PREMIUM PROFILE HEADER
========================= */

.profile-header{
    padding:44px;
    border-radius:36px;

    background:
        radial-gradient(
            circle at 88% 15%,
            rgba(255,255,255,.18),
            transparent 20%
        ),
        radial-gradient(
            circle at 10% 100%,
            rgba(255,255,255,.09),
            transparent 25%
        ),
        linear-gradient(
            135deg,
            #5d2ca5,
            #824bd5,
            #647ce8
        );

    color:white;

    box-shadow:
        0 30px 75px rgba(69,40,120,.24);

    position:relative;

    overflow:hidden;

    border:1px solid rgba(255,255,255,.16);
}

.profile-header::after{
    content:"🌷";

    position:absolute;

    right:45px;
    bottom:22px;

    font-size:78px;

    opacity:.55;

    animation:
        floatFlower 5s ease-in-out infinite;
}

.profile-header-content{
    position:relative;
    z-index:2;
}

.profile-header-flower{
    font-size:52px;
    margin-bottom:10px;
}

.profile-name{
    font-family:Georgia,serif;

    font-size:54px;

    color:white;

    letter-spacing:-1px;
}

.profile-role{
    color:#ffe5f1;

    font-size:21px;

    font-weight:800;

    margin-top:8px;
}

.profile-location{
    color:rgba(255,255,255,.88);

    margin-top:9px;

    font-size:15px;
}

/* =========================
   PREMIUM PROFILE CARDS
========================= */

.profile-grid{
    display:grid;
    grid-template-columns:repeat(2,1fr);
    gap:24px;
    margin-top:30px;
}

.profile-card-small{
    position:relative;
    overflow:hidden;

    padding:30px;

    border-radius:30px;

    background:
        linear-gradient(
            145deg,
            rgba(255,255,255,.94),
            rgba(250,245,255,.84)
        );

    backdrop-filter:blur(22px);

    border:1px solid rgba(255,255,255,.95);

    box-shadow:
        0 20px 45px rgba(83,52,120,.10),
        inset 0 1px 0 rgba(255,255,255,.9);

    transition:
        transform .35s ease,
        box-shadow .35s ease,
        border-color .35s ease;
}

.profile-card-small:hover{
    transform:
        translateY(-8px)
        scale(1.01);

    border-color:rgba(132,86,205,.18);

    box-shadow:
        0 30px 65px rgba(83,52,120,.16),
        0 0 0 1px rgba(160,110,225,.05);
}

.profile-card-small::before{
    content:"";

    position:absolute;

    width:170px;
    height:170px;

    right:-70px;
    top:-75px;

    border-radius:50%;

    background:
        radial-gradient(
            circle,
            rgba(174,135,244,.20),
            rgba(174,135,244,0)
        );

    pointer-events:none;
}

.profile-card-small::after{
    content:"";

    position:absolute;

    left:-55px;
    bottom:-65px;

    width:145px;
    height:145px;

    border-radius:50%;

    background:
        radial-gradient(
            circle,
            rgba(255,180,215,.16),
            rgba(255,180,215,0)
        );

    pointer-events:none;
}

.profile-card-full{
    grid-column:1/-1;
}

.profile-icon{
    position:relative;

    width:58px;
    height:58px;

    display:flex;
    align-items:center;
    justify-content:center;

    border-radius:19px;

    background:
        linear-gradient(
            135deg,
            #f8def0,
            #e6dcff
        );

    border:1px solid rgba(255,255,255,.9);

    box-shadow:
        0 10px 25px rgba(120,75,170,.12);

    font-size:28px;

    margin-bottom:18px;

    transition:.3s;
}

.profile-card-small:hover .profile-icon{
    transform:
        rotate(-5deg)
        scale(1.06);
}

.profile-card-small h3{
    position:relative;

    font-family:Georgia,serif;

    font-size:25px;

    color:#452668;

    margin-bottom:13px;

    letter-spacing:-.3px;
}

.profile-card-small p{
    position:relative;

    color:#71657e;

    line-height:1.85;

    font-size:15.5px;
}

.profile-skills{
    position:relative;

    display:flex;
    flex-wrap:wrap;

    gap:10px;
}

.profile-skill{
    padding:10px 15px;

    border-radius:50px;

    background:
        linear-gradient(
            135deg,
            #f4e9ff,
            #fde8f4
        );

    color:#6335a3;

    font-size:13px;

    font-weight:700;

    border:1px solid rgba(127,78,190,.09);

    box-shadow:
        0 5px 14px rgba(90,50,130,.06);

    transition:.25s;
}

.profile-skill:hover{
    transform:translateY(-3px);

    background:
        linear-gradient(
            135deg,
            #eadbff,
            #fbd8eb
        );
}

.project-item,
.achievement-item{
    position:relative;

    padding:15px 17px;

    margin-top:10px;

    border-radius:17px;

    background:
        linear-gradient(
            135deg,
            #fcf8ff,
            #f8f2ff
        );

    border:1px solid #eee3f6;

    color:#6e617b;

    line-height:1.6;

    transition:.25s;
}

.project-item:hover,
.achievement-item:hover{
    transform:translateX(5px);

    border-color:#dfcef3;

    box-shadow:
        0 8px 22px rgba(100,60,145,.08);
}

.profile-quote{
    grid-column:1/-1;

    position:relative;

    overflow:hidden;

    padding:36px 42px;

    border-radius:30px;

    background:
        radial-gradient(
            circle at 90% 20%,
            rgba(255,255,255,.17),
            transparent 25%
        ),
        linear-gradient(
            135deg,
            #6532ae,
            #7f4ed1,
            #6b7ee3
        );

    color:white;

    text-align:center;

    box-shadow:
        0 25px 55px rgba(98,52,170,.22);
}

.profile-quote::before{
    content:"🌸";

    position:absolute;

    left:25px;
    top:18px;

    font-size:38px;

    opacity:.55;
}

.profile-quote::after{
    content:"🌿";

    position:absolute;

    right:28px;
    bottom:15px;

    font-size:40px;

    opacity:.45;
}

.profile-quote .quote-mark{
    font-size:40px;

    animation:
        floatFlower 4s ease-in-out infinite;
}

.profile-quote p{
    position:relative;

    z-index:2;

    font-family:Georgia,serif;

    font-size:22px;

    line-height:1.65;

    font-style:italic;

    margin-top:8px;

    color:white;
}

/* =========================
   BALLOONS
========================= */

.balloon{
    position:fixed;
    bottom:-100px;
    z-index:9999;
    pointer-events:none;
    animation:balloonUp 4s ease-out forwards;
}

@keyframes balloonUp{
    0%{
        transform:translateY(0) rotate(0deg);
        opacity:1;
    }

    100%{
        transform:translateY(-120vh) rotate(25deg);
        opacity:0;
    }
}

/* =========================
   MOBILE
========================= */

@media(max-width:850px){

    .navbar{
        flex-direction:column;
        align-items:flex-start;
    }

    .nav-buttons{
        width:100%;
        flex-wrap:wrap;
    }

    .hero{
        padding:45px 28px;
    }

    .hero h1{
        font-size:50px;
    }

    .cards,
    .quotes,
    .profile-grid{
        grid-template-columns:1fr;
    }

    .profile-card-full,
    .profile-quote{
        grid-column:auto;
    }

}

</style>
</head>

<body>

<!-- NATURE -->

<div class="nature flower f1">🌸</div>
<div class="nature flower f2">🌷</div>
<div class="nature flower f3">🌼</div>
<div class="nature flower f4">🌺</div>

<div class="nature leaf l1">🌿</div>
<div class="nature leaf l2">🍃</div>

<div class="nature butterfly b1">🦋</div>
<div class="nature butterfly b2">🦋</div>


<div class="container">

    <!-- NAVBAR -->

    <div class="navbar">

        <div>

            <div class="logo">
                ✨ SkillSphere <span>AI</span>
            </div>

            <div class="logo-sub">
                AI CAREER INTELLIGENCE
            </div>

        </div>

        <div class="nav-buttons">

            <button
                class="nav-btn active"
                id="homeBtn"
                onclick="showPage('home')">

                🏠 Home

            </button>

            <button
                class="nav-btn"
                id="createBtn"
                onclick="showPage('create')">

                ✨ Create Profile

            </button>

            <button
                class="nav-btn"
                id="profileBtn"
                onclick="showPage('profile')">

                👤 My Profile

            </button>

        </div>

    </div>


    <!-- =========================
         HOME
    ========================= -->

    <div class="page active" id="home">

        <div class="hero">

            <div class="hero-flower-small">
                🌸
            </div>

            <div class="hero-flower">
                🌷
            </div>

            <div class="hero-content">

                <div class="badge">
                    ✨ AI-POWERED CAREER PLATFORM
                </div>

                <h1>
                    Build your
                    <span>professional</span>
                    identity.
                </h1>

                <p>
                    Transform your education, skills, projects and
                    achievements into a beautiful professional profile
                    that tells your real career story.
                </p>

                <div class="hero-actions">

                    <button
                        class="primary-btn"
                        onclick="showPage('create')">

                        ✨ Create My Profile

                    </button>

                    <button
                        class="secondary-btn"
                        onclick="document.getElementById('features').scrollIntoView({behavior:'smooth'})">

                        Explore Features →

                    </button>

                </div>

            </div>

        </div>


        <div
            class="title"
            id="features">

            Everything your career needs.

        </div>

        <div class="subtitle">
            One beautiful place for your professional journey.
        </div>


        <div class="cards">

            <div class="card">

                <div class="card-icon">
                    🎓
                </div>

                <h3>
                    Smart Profile
                </h3>

                <p>
                    Bring your education, experience and career journey
                    together into one polished professional identity.
                </p>

            </div>


            <div class="card">

                <div class="card-icon">
                    🤖
                </div>

                <h3>
                    AI Career Intelligence
                </h3>

                <p>
                    Turn your information into meaningful and
                    professional career-ready content.
                </p>

            </div>


            <div class="card">

                <div class="card-icon">
                    🚀
                </div>

                <h3>
                    Project Showcase
                </h3>

                <p>
                    Present your projects with technologies,
                    outcomes and real-world impact.
                </p>

            </div>


            <div class="card">

                <div class="card-icon">
                    🏆
                </div>

                <h3>
                    Achievement Wall
                </h3>

                <p>
                    Highlight hackathons, certifications, awards
                    and important milestones.
                </p>

            </div>


            <div class="card">

                <div class="card-icon">
                    💡
                </div>

                <h3>
                    Skill Intelligence
                </h3>

                <p>
                    Present your technical and soft skills
                    in an attractive visual format.
                </p>

            </div>


            <div class="card">

                <div class="card-icon">
                    🌱
                </div>

                <h3>
                    Career Growth
                </h3>

                <p>
                    Keep improving your professional identity
                    as your skills and experience grow.
                </p>

            </div>

        </div>


        <div class="title">
            A few words to remember ✨
        </div>


        <div class="quotes">

            <div class="quote">
                “Your career story is unique.
                Let AI help you present it beautifully.”
            </div>

            <div class="quote">
                “Skills show what you know.
                Your profile shows who you are.”
            </div>

            <div class="quote">
                “Don't just list your skills.
                Tell the story behind them.”
            </div>

        </div>

    </div>


    <!-- =========================
         CREATE PROFILE
    ========================= -->

    <div class="page" id="create">

        <div class="title">
            Create your professional identity 🌸
        </div>

        <div class="subtitle">
            No boring form. Just tell us your story naturally.
        </div>


        <div class="create-box">

            <div class="create-label">
                ✍️ Tell us about yourself
            </div>

            <div class="create-hint">

                Write everything in one paragraph:
                your name, education, skills, projects,
                achievements, experience, interests and
                career goals.

            </div>


            <textarea
                id="description"
                placeholder="Example: I am Aarav Sharma, a third-year B.Tech student specializing in Artificial Intelligence and Machine Learning..."></textarea>


            <button
                class="generate-btn"
                onclick="generateProfile()">

                ✨ Generate My Professional Profile

            </button>

        </div>

    </div>


    <!-- =========================
         PROFILE
    ========================= -->

    <div class="page" id="profile">

        <div class="title">
            ✨ Meet your professional identity
        </div>

        <div class="subtitle">
            Every skill, project and achievement — beautifully presented. 🌸
        </div>


        <!-- PROFILE HEADER -->

        <div class="profile-header">

            <div class="profile-header-content">

                <div class="profile-header-flower">
                    🌸
                </div>

                <div class="profile-name">

                    <span id="profileName">
                        Aarav Sharma
                    </span>

                </div>

                <div class="profile-role">
                    AI / ML Engineer
                </div>

                <div class="profile-location">
                    📍 Pune, Maharashtra
                </div>

            </div>

        </div>


        <!-- PROFILE CARDS -->

        <div class="profile-grid">


            <!-- ABOUT ME -->

            <div class="profile-card-small profile-card-full">

                <div class="profile-icon">
                    👋
                </div>

                <h3>
                    About Me
                </h3>

                <p id="profileSummary">
                    Your professional summary will appear here.
                </p>

            </div>


            <!-- EDUCATION -->

            <div class="profile-card-small">

                <div class="profile-icon">
                    🎓
                </div>

                <h3>
                    Education
                </h3>

                <p>
                    B.Tech in Artificial Intelligence
                    & Machine Learning
                </p>

                <p style="margin-top:8px;">
                    Sunrise Institute of Technology
                </p>

            </div>


            <!-- SKILLS -->

            <div class="profile-card-small">

                <div class="profile-icon">
                    💡
                </div>

                <h3>
                    Skills
                </h3>

                <div class="profile-skills">

                    <span class="profile-skill">
                        Python
                    </span>

                    <span class="profile-skill">
                        Machine Learning
                    </span>

                    <span class="profile-skill">
                        Deep Learning
                    </span>

                    <span class="profile-skill">
                        SQL
                    </span>

                    <span class="profile-skill">
                        TensorFlow
                    </span>

                    <span class="profile-skill">
                        PyTorch
                    </span>

                    <span class="profile-skill">
                        Power BI
                    </span>

                    <span class="profile-skill">
                        Git & GitHub
                    </span>

                </div>

            </div>


            <!-- PROJECTS -->

            <div class="profile-card-small">

                <div class="profile-icon">
                    🚀
                </div>

                <h3>
                    Featured Projects
                </h3>

                <div class="project-item">
                    🤖 AI Resume Analyzer
                </div>

                <div class="project-item">
                    🏥 Smart Healthcare Assistant
                </div>

                <div class="project-item">
                    📊 Predictive Analytics Dashboard
                </div>

            </div>


            <!-- EXPERIENCE -->

            <div class="profile-card-small">

                <div class="profile-icon">
                    💻
                </div>

                <h3>
                    Technical Experience
                </h3>

                <p>
                    Experience with data preprocessing,
                    machine learning model development,
                    data visualization, project development
                    and AI-powered applications.
                </p>

            </div>


            <!-- ACHIEVEMENTS -->

            <div class="profile-card-small">

                <div class="profile-icon">
                    🏆
                </div>

                <h3>
                    Achievements
                </h3>

                <div class="achievement-item">
                    🥇 Hackathon Participant
                </div>

                <div class="achievement-item">
                    🎯 Technical Competition Finalist
                </div>

                <div class="achievement-item">
                    ✨ AI/ML Project Showcase
                </div>

            </div>


            <!-- INTERESTS -->

            <div class="profile-card-small">

                <div class="profile-icon">
                    🌱
                </div>

                <h3>
                    Interests
                </h3>

                <p>
                    Artificial Intelligence, Generative AI,
                    Data Science, Natural Language Processing,
                    Computer Vision and innovative technology.
                </p>

            </div>


            <!-- CAREER GOAL -->

            <div class="profile-card-small">

                <div class="profile-icon">
                    🎯
                </div>

                <h3>
                    Career Goal
                </h3>

                <p>
                    To build intelligent technology solutions,
                    continuously learn emerging technologies
                    and grow as an AI/ML professional.
                </p>

            </div>


            <!-- QUOTE -->

            <div class="profile-quote">

                <div class="quote-mark">
                    ✨
                </div>

                <p>
                    “Your skills build your career,
                    but your story makes you memorable.”
                </p>

            </div>


        </div>

    </div>

</div>


<script>

/* =========================
   PAGE NAVIGATION
========================= */

function showPage(page){

    document
        .querySelectorAll(".page")
        .forEach(function(item){

            item.classList.remove("active");

        });


    document
        .getElementById(page)
        .classList.add("active");


    document
        .querySelectorAll(".nav-btn")
        .forEach(function(button){

            button.classList.remove("active");

        });


    if(page === "home"){

        document
            .getElementById("homeBtn")
            .classList.add("active");

    }


    if(page === "create"){

        document
            .getElementById("createBtn")
            .classList.add("active");

    }


    if(page === "profile"){

        document
            .getElementById("profileBtn")
            .classList.add("active");

    }


    window.scrollTo({
        top:0,
        behavior:"smooth"
    });

}


/* =========================
   BALLOONS
========================= */

function launchBalloons(){

    const balloons = [
        "🎈",
        "🎈",
        "🎈",
        "🎈",
        "🎈",
        "🎈",
        "🎈",
        "🎈"
    ];


    balloons.forEach(function(symbol,index){

        const balloon =
            document.createElement("div");

        balloon.className =
            "balloon";

        balloon.innerText =
            symbol;

        balloon.style.left =
            (5 + Math.random()*90) + "vw";

        balloon.style.fontSize =
            (30 + Math.random()*20) + "px";

        balloon.style.animationDelay =
            (index * 0.12) + "s";

        document.body.appendChild(balloon);


        setTimeout(function(){

            balloon.remove();

        },4500);

    });

}


/* =========================
   SOUND
========================= */

function successSound(){

    try{

        const AudioContext =
            window.AudioContext ||
            window.webkitAudioContext;

        const ctx =
            new AudioContext();

        const frequencies = [
            523.25,
            659.25,
            783.99
        ];


        frequencies.forEach(
            function(freq,index){

                const oscillator =
                    ctx.createOscillator();

                const gain =
                    ctx.createGain();


                oscillator.type =
                    "sine";

                oscillator.frequency.value =
                    freq;


                gain.gain.setValueAtTime(
                    0.0001,
                    ctx.currentTime + index*0.12
                );


                gain.gain.exponentialRampToValueAtTime(
                    0.08,
                    ctx.currentTime + index*0.12 + 0.03
                );


                gain.gain.exponentialRampToValueAtTime(
                    0.0001,
                    ctx.currentTime + index*0.12 + 0.28
                );


                oscillator.connect(gain);

                gain.connect(
                    ctx.destination
                );


                oscillator.start(
                    ctx.currentTime + index*0.12
                );


                oscillator.stop(
                    ctx.currentTime + index*0.12 + 0.30
                );

            }
        );

    }catch(error){

        console.log(
            "Sound unavailable"
        );

    }

}


/* =========================
   GENERATE PROFILE
   ONLY NAME DETECTION CHANGED
========================= */

function generateProfile(){

    const text =
        document
            .getElementById("description")
            .value
            .trim();


    if(text === ""){

        alert(
            "🌸 Please describe yourself first."
        );

        return;

    }


    /* =========================
       NAME DETECTION
    ========================= */

    let name = "Aarav Sharma";


    const namePatterns = [

        /* My name is Riya Mehta */
        /My name is\s+([A-Za-z]+(?:\s+[A-Za-z]+){0,3})/i,

        /* I am Riya Mehta */
        /I am\s+([A-Za-z]+(?:\s+[A-Za-z]+){0,3})/i,

        /* I'm Riya Mehta */
        /I'm\s+([A-Za-z]+(?:\s+[A-Za-z]+){0,3})/i,

        /* Riya Mehta is a final-year... */
        /^([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,2})\s+is\b/

    ];


    for(
        const pattern of namePatterns
    ){

        const match =
            text.match(pattern);


        if(match){

            name =
                match[1].trim();

            break;

        }

    }


    /* =========================
       ROLE DETECTION
    ========================= */

    let role =
        "AI / ML Engineer";


    if(
        /data scientist|data science/i.test(text)
    ){

        role =
            "Data Scientist";

    }

    else if(
        /cybersecurity|cyber security/i.test(text)
    ){

        role =
            "Cybersecurity Engineer";

    }

    else if(
        /full stack|full-stack/i.test(text)
    ){

        role =
            "Full Stack Developer";

    }

    else if(
        /software engineer|software developer/i.test(text)
    ){

        role =
            "Software Engineer";

    }

    else if(
        /machine learning/i.test(text)
    ){

        role =
            "Machine Learning Engineer";

    }

    else if(
        /artificial intelligence|ai\/ml|ai\/ml engineer/i.test(text)
    ){

        role =
            "AI / ML Engineer";

    }


    /* =========================
       LOCATION DETECTION
    ========================= */

    let location =
        "India";


    const locations = [

        "Bengaluru",
        "Bangalore",
        "Hyderabad",
        "Mumbai",
        "Pune",
        "Delhi",
        "New Delhi",
        "Chennai",
        "Kolkata",
        "Ahmedabad",
        "Nagpur",
        "Jaipur",
        "Indore"

    ];


    for(
        const city of locations
    ){

        if(
            new RegExp(city,"i").test(text)
        ){

            location =
                city;

            break;

        }

    }


    /* =========================
       UPDATE PROFILE
    ========================= */

    document
        .getElementById("profileName")
        .innerText =
        name;


    document
        .querySelector(".profile-role")
        .innerText =
        role;


    document
        .querySelector(".profile-location")
        .innerText =
        "📍 " + location;


    document
        .getElementById("profileSummary")
        .innerText =
        text;


    /* =========================
       ANIMATION
    ========================= */

    launchBalloons();

    successSound();


    setTimeout(function(){

        showPage("profile");

    },500);

}

</script>

</body>
</html>
"""

components.html(
    html,
    height=3200,
    scrolling=True
)
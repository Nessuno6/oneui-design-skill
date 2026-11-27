// React shell for a One UI-style web app (archetype A: hero list + floating bottom nav + top action pill).
// npm i @thatjoshguy/oneui-icons    — ALWAYS pass color (the package default is 'white').
// import './oneui.css'
import { useEffect, useState } from 'react';
import { TwIcAbSettingMtrl, TwIcAbEditMtrl, IcInfo, IcAudioCall, ListIcCar } from '@thatjoshguy/oneui-icons';

const ICON = { size: 24, color: 'currentColor' } as const;

export function OneUiShell() {
  const [tab, setTab] = useState(0);
  const [collapsed, setCollapsed] = useState(false);
  useEffect(() => {
    const onScroll = () => setCollapsed(window.scrollY > window.innerHeight * 0.348 - 64);
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  const actions = (
    <>
      <button className="oui-icon-btn" aria-label="Edit"><TwIcAbEditMtrl {...ICON} /></button>
      <button className="oui-icon-btn" aria-label="Settings"><TwIcAbSettingMtrl {...ICON} /></button>
    </>
  );

  return (
    <>
      <div className="oui-veil-top" />
      {collapsed && <div className="oui-top-pill oui-glass">{actions}</div>}

      <main className="oui-page">
        <header className="oui-hero" style={{ opacity: collapsed ? 0 : 1 }}>
          <h1>Phone</h1>
          <p>12 contacts</p>
          <div className="actions">{actions}</div>
        </header>

        <div className="oui-label">Today</div>
        <section className="oui-card">
          <div className="oui-row"><IcAudioCall {...ICON} /><div><div className="t">Alex Kim</div><div className="s">Mobile · 19:31</div></div></div>
          <div className="oui-row"><ListIcCar {...ICON} /><div><div className="t">Car</div><div className="v">Connected</div></div></div>
          <div className="oui-row"><IcInfo {...ICON} /><div><div className="t">About</div></div></div>
        </section>
      </main>

      <div className="oui-veil-bottom" />
      <nav className="oui-bottom-nav oui-glass" role="tablist">
        {['Keypad', 'Recents', 'Contacts'].map((label, i) => (
          <button key={label} role="tab" aria-selected={tab === i} onClick={() => setTab(i)}>
            <IcAudioCall {...ICON} /> {/* replace with the right One UI icon or a logged ONEUI-FALLBACK */}
            <span>{label}</span>
          </button>
        ))}
      </nav>
    </>
  );
}

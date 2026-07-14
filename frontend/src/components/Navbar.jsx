// frontend/src/components/Navbar.jsx
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function Navbar() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <nav style={styles.nav}>
      <Link to="/" style={styles.logo}>🩺 AI 건강 디지털 트윈</Link>
      <div style={styles.menu}>
        {user ? (
          <>
            <Link to="/" style={styles.link}>대시보드</Link>
            <Link to="/input" style={styles.link}>건강 입력</Link>
            <span style={styles.username}>{user.name}님</span>
            <button onClick={handleLogout} style={styles.btn}>로그아웃</button>
          </>
        ) : (
          <>
            <Link to="/login" style={styles.link}>로그인</Link>
            <Link to="/register" style={styles.link}>회원가입</Link>
          </>
        )}
      </div>
    </nav>
  )
}

const styles = {
  nav: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    padding: '14px 32px',
    backgroundColor: '#1E293B',
    borderBottom: '1px solid #334155',
  },
  logo: {
    color: '#60A5FA',
    fontWeight: '700',
    fontSize: '18px',
    textDecoration: 'none',
  },
  menu: {
    display: 'flex',
    alignItems: 'center',
    gap: '20px',
  },
  link: {
    color: '#CBD5E1',
    textDecoration: 'none',
    fontSize: '14px',
  },
  username: {
    color: '#94A3B8',
    fontSize: '14px',
  },
  btn: {
    backgroundColor: '#EF4444',
    color: 'white',
    border: 'none',
    padding: '6px 14px',
    borderRadius: '6px',
    cursor: 'pointer',
    fontSize: '14px',
  },
}
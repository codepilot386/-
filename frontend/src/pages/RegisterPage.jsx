// frontend/src/pages/RegisterPage.jsx
import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import api from '../api/axios'

export default function RegisterPage() {
  const navigate = useNavigate()
  const [form, setForm] = useState({ name: '', email: '', password: '' })
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    setLoading(true)
    try {
      await api.post('/users/', form)
      alert('회원가입 완료! 로그인해주세요.')
      navigate('/login')
    } catch (err) {
      setError(err.response?.data?.detail || '회원가입에 실패했습니다.')
    } finally {
      setLoading(false)
    }
  }

  const update = (key) => (e) => setForm({ ...form, [key]: e.target.value })

  return (
    <div style={styles.container}>
      <div style={styles.card}>
        <h1 style={styles.title}>📋 회원가입</h1>
        <p style={styles.subtitle}>나만의 건강 디지털 트윈 시작하기</p>

        <form onSubmit={handleSubmit}>
          <div style={styles.field}>
            <label style={styles.label}>이름</label>
            <input style={styles.input} value={form.name} onChange={update('name')} placeholder="홍길동" required />
          </div>
          <div style={styles.field}>
            <label style={styles.label}>이메일</label>
            <input style={styles.input} type="email" value={form.email} onChange={update('email')} placeholder="example@email.com" required />
          </div>
          <div style={styles.field}>
            <label style={styles.label}>비밀번호 (8자 이상)</label>
            <input style={styles.input} type="password" value={form.password} onChange={update('password')} placeholder="비밀번호" required />
          </div>
          {error && <p style={styles.error}>{error}</p>}
          <button style={styles.btn} type="submit" disabled={loading}>
            {loading ? '처리 중...' : '가입하기'}
          </button>
        </form>

        <p style={styles.footer}>
          이미 계정이 있으신가요?{' '}
          <Link to="/login" style={styles.linkText}>로그인</Link>
        </p>
      </div>
    </div>
  )
}

const styles = {
  container: { minHeight: '100vh', backgroundColor: '#0F172A', display: 'flex', alignItems: 'center', justifyContent: 'center' },
  card: { backgroundColor: '#1E293B', padding: '40px', borderRadius: '16px', width: '100%', maxWidth: '400px', border: '1px solid #334155' },
  title: { color: '#F1F5F9', textAlign: 'center', marginBottom: '4px' },
  subtitle: { color: '#64748B', textAlign: 'center', marginBottom: '32px' },
  field: { marginBottom: '16px' },
  label: { display: 'block', color: '#94A3B8', fontSize: '13px', marginBottom: '6px' },
  input: { width: '100%', padding: '12px', backgroundColor: '#0F172A', border: '1px solid #334155', borderRadius: '8px', color: '#F1F5F9', fontSize: '15px', boxSizing: 'border-box' },
  error: { color: '#EF4444', fontSize: '13px', marginBottom: '12px' },
  btn: { width: '100%', padding: '13px', backgroundColor: '#3B82F6', color: 'white', border: 'none', borderRadius: '8px', fontSize: '15px', fontWeight: '700', cursor: 'pointer', marginTop: '8px' },
  footer: { color: '#64748B', textAlign: 'center', marginTop: '20px', fontSize: '14px' },
  linkText: { color: '#3B82F6' },
}
// frontend/src/pages/HealthInputPage.jsx
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../api/axios'

const INITIAL = {
  age: '', gender: 'male', height: '', weight: '',
  sleep_hours: '', exercise_count: '', exercise_minutes: '',
  stress_level: 3, water_intake: '',
  smoking: false, drinking: false, caffeine_mg: '',
}

export default function HealthInputPage() {
  const navigate = useNavigate()
  const [form, setForm] = useState(INITIAL)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const update = (key) => (e) => {
    const val = e.target.type === 'checkbox' ? e.target.checked : e.target.value
    setForm({ ...form, [key]: val })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    setLoading(true)
    try {
      await api.post('/health-data', {
        ...form,
        age: Number(form.age),
        height: Number(form.height),
        weight: Number(form.weight),
        sleep_hours: Number(form.sleep_hours),
        exercise_count: Number(form.exercise_count),
        exercise_minutes: Number(form.exercise_minutes),
        stress_level: Number(form.stress_level),
        water_intake: Number(form.water_intake),
        caffeine_mg: form.caffeine_mg ? Number(form.caffeine_mg) : null,
      })
      alert('저장 완료!')
      navigate('/')
    } catch (err) {
      setError(err.response?.data?.detail || '저장에 실패했습니다.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={styles.container}>
      <div style={styles.card}>
        <h2 style={styles.title}>건강 정보 입력</h2>

        <form onSubmit={handleSubmit}>
          <Section title="기본 정보">
            <Row label="나이"><input style={styles.input} type="number" value={form.age} onChange={update('age')} placeholder="예: 22" required /></Row>
            <Row label="성별">
              <select style={styles.input} value={form.gender} onChange={update('gender')}>
                <option value="male">남성</option>
                <option value="female">여성</option>
                <option value="other">기타</option>
              </select>
            </Row>
            <Row label="키 (cm)"><input style={styles.input} type="number" value={form.height} onChange={update('height')} placeholder="예: 175" required /></Row>
            <Row label="몸무게 (kg)"><input style={styles.input} type="number" value={form.weight} onChange={update('weight')} placeholder="예: 70" required /></Row>
          </Section>

          <Section title="생활습관">
            <Row label="수면 시간 (시간)"><input style={styles.input} type="number" step="0.5" value={form.sleep_hours} onChange={update('sleep_hours')} placeholder="예: 7" required /></Row>
            <Row label="주간 운동 횟수 (회)"><input style={styles.input} type="number" value={form.exercise_count} onChange={update('exercise_count')} placeholder="예: 3" required /></Row>
            <Row label="1회 운동 시간 (분)"><input style={styles.input} type="number" value={form.exercise_minutes} onChange={update('exercise_minutes')} placeholder="예: 40" required /></Row>
            <Row label={`스트레스 수준: ${form.stress_level}단계`}>
              <input type="range" min="1" max="5" value={form.stress_level} onChange={update('stress_level')} style={{ width: '100%' }} />
              <div style={styles.rangeLabel}><span>낮음</span><span>높음</span></div>
            </Row>
            <Row label="수분 섭취량 (L)"><input style={styles.input} type="number" step="0.1" value={form.water_intake} onChange={update('water_intake')} placeholder="예: 1.5" required /></Row>
          </Section>

          <Section title="선택 정보">
            <Row label="흡연 여부">
              <label style={styles.checkLabel}>
                <input type="checkbox" checked={form.smoking} onChange={update('smoking')} />
                <span style={{ marginLeft: 8 }}>흡연함</span>
              </label>
            </Row>
            <Row label="음주 여부">
              <label style={styles.checkLabel}>
                <input type="checkbox" checked={form.drinking} onChange={update('drinking')} />
                <span style={{ marginLeft: 8 }}>음주함</span>
              </label>
            </Row>
            <Row label="카페인 (mg/일)"><input style={styles.input} type="number" value={form.caffeine_mg} onChange={update('caffeine_mg')} placeholder="예: 200" /></Row>
          </Section>

          {error && <p style={styles.error}>{error}</p>}
          <button style={styles.btn} type="submit" disabled={loading}>
            {loading ? '저장 중...' : '저장하고 점수 확인하기'}
          </button>
        </form>
      </div>
    </div>
  )
}

function Section({ title, children }) {
  return (
    <div style={{ marginBottom: 24 }}>
      <h3 style={{ color: '#60A5FA', marginBottom: 12, fontSize: 15 }}>{title}</h3>
      {children}
    </div>
  )
}

function Row({ label, children }) {
  return (
    <div style={{ marginBottom: 14 }}>
      <label style={{ display: 'block', color: '#94A3B8', fontSize: 13, marginBottom: 6 }}>{label}</label>
      {children}
    </div>
  )
}

const styles = {
  container: { minHeight: '100vh', backgroundColor: '#0F172A', padding: '32px 16px' },
  card: { maxWidth: 600, margin: '0 auto', backgroundColor: '#1E293B', padding: 32, borderRadius: 16, border: '1px solid #334155' },
  title: { color: '#F1F5F9', marginBottom: 24 },
  input: { width: '100%', padding: '10px 12px', backgroundColor: '#0F172A', border: '1px solid #334155', borderRadius: 8, color: '#F1F5F9', fontSize: 14, boxSizing: 'border-box' },
  rangeLabel: { display: 'flex', justifyContent: 'space-between', color: '#64748B', fontSize: 12, marginTop: 4 },
  checkLabel: { color: '#F1F5F9', cursor: 'pointer' },
  error: { color: '#EF4444', fontSize: 13, marginBottom: 12 },
  btn: { width: '100%', padding: 13, backgroundColor: '#3B82F6', color: 'white', border: 'none', borderRadius: 8, fontSize: 15, fontWeight: 700, cursor: 'pointer' },
}
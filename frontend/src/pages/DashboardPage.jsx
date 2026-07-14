// frontend/src/pages/DashboardPage.jsx
import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Radar, Bar } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  RadialLinearScale,
  PointElement,
  LineElement,
  Filler,
  Tooltip,
  Legend,
  CategoryScale,
  LinearScale,
  BarElement,
} from 'chart.js'
import api from '../api/axios'

ChartJS.register(
  RadialLinearScale, PointElement, LineElement, Filler,
  Tooltip, Legend, CategoryScale, LinearScale, BarElement
)

const GRADE_COLOR = {
  '매우 건강': '#22C55E',
  '양호': '#3B82F6',
  '주의': '#F59E0B',
  '위험': '#EF4444',
}

export default function DashboardPage() {
  const navigate = useNavigate()
  const [score, setScore] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    api.get('/score/me')
      .then((res) => setScore(res.data))
      .catch((err) => {
        if (err.response?.status === 404) {
          setError('no_data')
        } else {
          setError('error')
        }
      })
      .finally(() => setLoading(false))
  }, [])

  if (loading) return <Center><p style={{ color: '#94A3B8' }}>불러오는 중...</p></Center>

  if (error === 'no_data') return (
    <Center>
      <div style={styles.emptyCard}>
        <p style={{ fontSize: 48 }}>📋</p>
        <h2 style={{ color: '#F1F5F9' }}>건강 데이터가 없습니다</h2>
        <p style={{ color: '#64748B' }}>건강 정보를 입력하면 점수와 분석을 보여드려요</p>
        <button style={styles.btn} onClick={() => navigate('/input')}>건강 정보 입력하기</button>
      </div>
    </Center>
  )

  if (error) return <Center><p style={{ color: '#EF4444' }}>데이터를 불러오지 못했습니다.</p></Center>

  const gradeColor = GRADE_COLOR[score.grade] || '#3B82F6'
  const bd = score.breakdown

  // 레이더 차트 데이터
  const radarData = {
    labels: ['BMI', '수면', '운동', '스트레스', '수분', '생활습관'],
    datasets: [{
      label: '건강 점수',
      data: [
        (bd.bmi.score / bd.bmi.max) * 100,
        (bd.sleep.score / bd.sleep.max) * 100,
        (bd.exercise.score / bd.exercise.max) * 100,
        (bd.stress.score / bd.stress.max) * 100,
        (bd.water.score / bd.water.max) * 100,
        (bd.lifestyle.score / bd.lifestyle.max) * 100,
      ],
      backgroundColor: `${gradeColor}33`,
      borderColor: gradeColor,
      borderWidth: 2,
    }],
  }

  // 미래 예측 바 차트 데이터
  const barData = {
    labels: score.simulation.map((s) => s.period),
    datasets: [{
      label: '예상 건강 점수',
      data: score.simulation.map((s) => s.projected_score),
      backgroundColor: score.simulation.map((s) =>
        s.score_delta >= 0 ? '#22C55E88' : '#EF444488'
      ),
      borderColor: score.simulation.map((s) =>
        s.score_delta >= 0 ? '#22C55E' : '#EF4444'
      ),
      borderWidth: 2,
    }],
  }

  return (
    <div style={styles.container}>
      {/* 점수 카드 */}
      <div style={styles.scoreCard}>
        <div style={{ ...styles.scoreBadge, borderColor: gradeColor }}>
          <span style={{ ...styles.scoreNumber, color: gradeColor }}>{score.total_score}</span>
          <span style={styles.scoreUnit}>/ 100</span>
        </div>
        <div>
          <h2 style={{ ...styles.grade, color: gradeColor }}>{score.grade}</h2>
          <p style={styles.bmi}>BMI: {score.bmi}</p>
        </div>
        <button style={styles.inputBtn} onClick={() => navigate('/input')}>데이터 수정</button>
      </div>

      {/* 항목별 점수 */}
      <div style={styles.section}>
        <h3 style={styles.sectionTitle}>항목별 점수</h3>
        <div style={styles.grid}>
          {Object.entries({
            'BMI': bd.bmi, '수면': bd.sleep, '운동': bd.exercise,
            '스트레스': bd.stress, '수분': bd.water, '생활습관': bd.lifestyle,
          }).map(([name, item]) => (
            <div key={name} style={styles.itemCard}>
              <p style={styles.itemName}>{name}</p>
              <p style={styles.itemScore}>{item.score}<span style={styles.itemMax}>/{item.max}</span></p>
              <p style={styles.itemLabel}>{item.label}</p>
              <div style={styles.barTrack}>
                <div style={{ ...styles.barFill, width: `${(item.score / item.max) * 100}%`, backgroundColor: gradeColor }} />
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* 레이더 차트 */}
      <div style={styles.section}>
        <h3 style={styles.sectionTitle}>건강 밸런스</h3>
        <div style={styles.chartBox}>
          <Radar data={radarData} options={{ scales: { r: { min: 0, max: 100, ticks: { color: '#64748B' }, grid: { color: '#334155' }, pointLabels: { color: '#94A3B8' } } }, plugins: { legend: { display: false } } }} />
        </div>
      </div>

      {/* 위험 요소 */}
      <div style={styles.section}>
        <h3 style={styles.sectionTitle}>⚠️ 위험 요소</h3>
        <div style={styles.riskCard}>
          {score.risk_factors.map((r, i) => (
            <div key={i} style={styles.riskRow}>
              <span style={styles.riskDot}>•</span>
              <span style={styles.riskText}>{r}</span>
            </div>
          ))}
        </div>
      </div>

      {/* 미래 시뮬레이션 */}
      <div style={styles.section}>
        <h3 style={styles.sectionTitle}>🔮 미래 건강 예측</h3>
        <div style={styles.chartBox}>
          <Bar data={barData} options={{
            scales: {
              y: { min: 0, max: 100, ticks: { color: '#64748B' }, grid: { color: '#334155' } },
              x: { ticks: { color: '#94A3B8' }, grid: { display: false } },
            },
            plugins: { legend: { display: false } },
          }} />
        </div>
        <div style={styles.simGrid}>
          {score.simulation.map((s) => (
            <div key={s.key} style={styles.simCard}>
              <p style={styles.simPeriod}>{s.period}</p>
              <p style={{ ...styles.simScore, color: s.score_delta >= 0 ? '#22C55E' : '#EF4444' }}>{s.projected_score}점</p>
              <p style={styles.simDelta}>{s.score_delta >= 0 ? '+' : ''}{s.score_delta}점</p>
              <p style={styles.simWeight}>{s.projected_weight}kg</p>
              <p style={styles.simTrend}>{s.trend}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

function Center({ children }) {
  return <div style={{ minHeight: '80vh', display: 'flex', alignItems: 'center', justifyContent: 'center', backgroundColor: '#0F172A' }}>{children}</div>
}

const styles = {
  container: { backgroundColor: '#0F172A', minHeight: '100vh', padding: '24px 16px' },
  scoreCard: { maxWidth: 800, margin: '0 auto 24px', backgroundColor: '#1E293B', borderRadius: 16, padding: 24, border: '1px solid #334155', display: 'flex', alignItems: 'center', gap: 24, flexWrap: 'wrap' },
  scoreBadge: { width: 100, height: 100, borderRadius: '50%', border: '4px solid', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' },
  scoreNumber: { fontSize: 36, fontWeight: 800 },
  scoreUnit: { color: '#64748B', fontSize: 12 },
  grade: { fontSize: 22, fontWeight: 700, margin: 0 },
  bmi: { color: '#94A3B8', marginTop: 4 },
  inputBtn: { marginLeft: 'auto', padding: '8px 16px', backgroundColor: '#334155', color: '#CBD5E1', border: 'none', borderRadius: 8, cursor: 'pointer' },
  section: { maxWidth: 800, margin: '0 auto 24px', backgroundColor: '#1E293B', borderRadius: 16, padding: 24, border: '1px solid #334155' },
  sectionTitle: { color: '#F1F5F9', marginBottom: 16, fontSize: 16 },
  grid: { display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 12 },
  itemCard: { backgroundColor: '#0F172A', borderRadius: 10, padding: 14, border: '1px solid #334155' },
  itemName: { color: '#94A3B8', fontSize: 12, margin: '0 0 4px' },
  itemScore: { color: '#F1F5F9', fontSize: 20, fontWeight: 700, margin: '0 0 2px' },
  itemMax: { color: '#64748B', fontSize: 12, fontWeight: 400 },
  itemLabel: { color: '#64748B', fontSize: 11, margin: '0 0 8px' },
  barTrack: { height: 4, backgroundColor: '#334155', borderRadius: 2, overflow: 'hidden' },
  barFill: { height: 4, borderRadius: 2, transition: 'width 0.5s' },
  chartBox: { maxWidth: 500, margin: '0 auto' },
  riskCard: { backgroundColor: '#0F172A', borderRadius: 10, padding: 16, border: '1px solid #334155' },
  riskRow: { display: 'flex', alignItems: 'flex-start', marginBottom: 8 },
  riskDot: { color: '#F59E0B', marginRight: 8, fontSize: 18, lineHeight: '20px' },
  riskText: { color: '#CBD5E1', fontSize: 14, lineHeight: '20px' },
  simGrid: { display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 12, marginTop: 16 },
  simCard: { backgroundColor: '#0F172A', borderRadius: 10, padding: 14, border: '1px solid #334155', textAlign: 'center' },
  simPeriod: { color: '#94A3B8', fontSize: 12, margin: '0 0 6px' },
  simScore: { fontSize: 22, fontWeight: 800, margin: '0 0 2px' },
  simDelta: { color: '#64748B', fontSize: 12, margin: '0 0 4px' },
  simWeight: { color: '#94A3B8', fontSize: 12, margin: '0 0 2px' },
  simTrend: { color: '#64748B', fontSize: 11 },
  emptyCard: { backgroundColor: '#1E293B', padding: 40, borderRadius: 16, textAlign: 'center', border: '1px solid #334155' },
  btn: { marginTop: 20, padding: '12px 24px', backgroundColor: '#3B82F6', color: 'white', border: 'none', borderRadius: 8, cursor: 'pointer', fontSize: 15, fontWeight: 700 },
}
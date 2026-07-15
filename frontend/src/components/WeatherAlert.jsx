import { useEffect } from 'react'
import alertSfx from '../../public/alert.mp3'
import { getLatestAlert } from '../services/api'

export default function WeatherAlert({ pollInterval = 1800000 }){
  useEffect(()=>{
    let audio = null
    try{ audio = new Audio(alertSfx); audio.preload = 'auto' }catch(e){ audio = null }
    let mounted = true
    const check = async ()=>{
      try{
        const res = await getLatestAlert()
        if(res.should_alert){
          console.log('Weather alert:', res.message)
          try{ audio && audio.play() }catch(e){}
          if('Notification' in window){
            if(Notification.permission === 'default') Notification.requestPermission()
            if(Notification.permission === 'granted'){ new Notification('Fishing Alert', { body: res.message }) }
          }
        }
      }catch(e){ console.error('Alert check failed', e) }
    }
    check()
    const id = setInterval(()=>{ if(mounted) check() }, pollInterval)
    return ()=>{ mounted=false; clearInterval(id) }
  },[pollInterval])
  return null
}

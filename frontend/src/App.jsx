import { useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { Search, ShoppingBag, UserRound, Menu, ArrowLeft, Sparkles, Instagram, Heart } from 'lucide-react'
import { getProducts } from './services/api'

const demo = [
 {id:1,name:'Sauvage Elixir',brand_name:'DIOR',volume_ml:60,price_rial:148000000,fragrance_family:'چوبی و ادویه‌ای',scent_profile:'گرم • تلخ • رسمی',description:'رایحه‌ای عمیق و ماندگار با شخصیت ادویه‌ای و چوبی.',image_url:'https://images.unsplash.com/photo-1594035910387-fea47794261f?w=900'},
 {id:2,name:'Bleu de Chanel',brand_name:'CHANEL',volume_ml:100,price_rial:172000000,fragrance_family:'چوبی معطر',scent_profile:'شیک • روزمره • چهارفصل',description:'ترکیبی متعادل و مدرن برای استفاده روزانه و رسمی.',image_url:'https://images.unsplash.com/photo-1592945403244-b3fbafd7f539?w=900'},
 {id:3,name:'Oud Wood',brand_name:'TOM FORD',volume_ml:50,price_rial:215000000,fragrance_family:'چوبی شرقی',scent_profile:'گرم • لوکس • خاص',description:'رایحه‌ای چوبی با حس گرم و مجلل.',image_url:'https://images.unsplash.com/photo-1615634260167-c8cdede054de?w=900'},
 {id:4,name:'Bright Crystal',brand_name:'VERSACE',volume_ml:90,price_rial:98000000,fragrance_family:'گلی میوه‌ای',scent_profile:'خنک • لطیف • روزانه',description:'رایحه‌ای شفاف و لطیف با حال‌وهوای گلی.',image_url:'https://images.unsplash.com/photo-1595425970377-c9703cf48b6d?w=900'}
]
const money = n => new Intl.NumberFormat('fa-IR').format(n) + ' ریال'
function ProductCard({p,onAdd}) { return <article className="product-card"><div className="product-photo"><img src={p.image_url || 'https://images.unsplash.com/photo-1594035910387-fea47794261f?w=900'} alt={p.name}/><button className="heart" aria-label="افزودن به علاقه‌مندی"><Heart size={18}/></button><span className="volume">{p.volume_ml} ML</span></div><div className="product-info"><small>{p.brand_name}</small><h3>{p.name}</h3><p>{p.scent_profile || p.fragrance_family}</p><div className="product-bottom"><b>{money(p.price_rial)}</b><button onClick={()=>onAdd(p)} aria-label="افزودن به سبد"><ShoppingBag size={17}/></button></div></div></article> }
export default function App(){
 const [products,setProducts]=useState(demo),[search,setSearch]=useState(''),[cart,setCart]=useState([]),[menu,setMenu]=useState(false)
 useEffect(()=>{getProducts().then(d=>{if(Array.isArray(d)&&d.length)setProducts(d)}).catch(()=>{})},[])
 const filtered=useMemo(()=>products.filter(p=>(p.name+' '+p.brand_name+' '+(p.scent_profile||'')).toLowerCase().includes(search.toLowerCase())),[products,search])
 const add=p=>setCart(old=>[...old,p])
 return <div className="site-shell"><div className="announcement">تجربه‌ای متفاوت از جهان عطرها <span>✦</span> ارسال آزمایشی رایگان برای سفارش‌های ویژه</div>
 <header className="header"><button className="icon-btn mobile-menu" onClick={()=>setMenu(!menu)}><Menu/></button><Link to="/" className="brand"><span>LOOX</span><i>SELECT</i></Link><nav className={menu?'nav open':'nav'}><a href="#collection">کالکشن عطرها</a><a href="#brands">برندها</a><a href="#story">داستان ما</a></nav><div className="header-actions"><button className="icon-btn" aria-label="حساب کاربری"><UserRound/></button><button className="icon-btn cart-button" aria-label="سبد خرید"><ShoppingBag/><em>{cart.length}</em></button></div></header>
 <main><section className="hero"><div className="hero-copy"><span className="eyebrow"><Sparkles size={15}/> THE ART OF SCENT</span><h1>امضای تو،<br/><strong>رایحه‌ی توست.</strong></h1><p>مجموعه‌ای منتخب از عطرهای ماندگار؛ برای لحظه‌هایی که قرار است به‌یاد بمانند.</p><a className="gold-button" href="#collection">کشف کالکشن <ArrowLeft size={17}/></a><div className="hero-note"><span>01 / 04</span><i/> CURATED FRAGRANCES</div></div><div className="hero-image"><img src="https://images.unsplash.com/photo-1547887538-e3a2f32cb1cc?w=1400" alt="Luxury perfume"/></div><div className="hero-vertical">SCENT IS A LANGUAGE</div></section>
 <section className="intro" id="story"><span className="eyebrow">A MORE PERSONAL LUXURY</span><h2>هر رایحه، روایتی <em>منحصر‌به‌فرد</em></h2><p>انتخابی دقیق از جهان عطر؛ از رایحه‌های روزمره تا امضاهای جسورانه و ماندگار.</p></section>
 <section className="collection" id="collection"><div className="section-heading"><div><span className="eyebrow">THE EDIT</span><h2>انتخاب ویژه‌ی ما</h2></div><div className="searchbox"><Search size={18}/><input value={search} onChange={e=>setSearch(e.target.value)} placeholder="جستجوی نام یا برند عطر..."/></div></div><div className="product-grid">{filtered.map(p=><ProductCard key={p.id} p={p} onAdd={add}/>)}</div>{!filtered.length&&<p className="empty">محصولی پیدا نشد.</p>}</section>
 <section className="brand-strip" id="brands"><span>SELECTED HOUSES</span><b>DIOR</b><b>CHANEL</b><b>VERSACE</b><b>TOM FORD</b><b>YSL</b></section>
 <section className="newsletter"><span className="eyebrow">THE SCENT LETTER</span><h2>دنیای رایحه‌ها را دنبال کن.</h2><p>برای آشنایی با انتخاب‌های تازه و داستان عطرها.</p><div><input placeholder="آدرس ایمیل شما" type="email"/><button>عضویت <ArrowLeft size={16}/></button></div></section></main>
 <footer><Link to="/" className="brand"><span>LOOX</span><i>SELECT</i></Link><p>انتخابی برای سلیقه‌های متمایز.</p><small>© {new Date().getFullYear()} LOOX SELECT — Demo storefront</small><span className="social"><Instagram/></span></footer>
 {cart.length>0&&<div className="cart-toast">سبد خرید: {cart.length} محصول · {money(cart.reduce((s,p)=>s+p.price_rial,0))}</div>}</div>
}

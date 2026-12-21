import { useEffect, useState } from "react";
import api from "../services/api";
import ProductCard from "../components/ProductCard";
import { Link } from "react-router-dom";
function Products() {
  const [search, setSearch] = useState("");
 const [products, setProducts] =
   useState([]);
   const [budget, setBudget] =
  useState("All");
const [category, setCategory] =
  useState("All");
  const [sort, setSort] =
  useState("");
 useEffect(() => {
    async function getProducts() {
      try {
        const { data } = await api.get("/products");
        setProducts(data);
      } catch (error) {
        console.error("Could not load products:", error);
      }
    }
     getProducts();
  }, []);

 async function deleteProduct(id) {
    await api.delete(`/products/${id}`);

    setProducts((currentProducts) =>
      currentProducts.filter((product) => product.id !== id)
    );
  }
async function deleteProduct(id) {

 await api.delete(
   `/products/${id}`
 );

setProducts((currentProducts) =>
      currentProducts.filter((product) => product.id !== id)
    );
  }
  const categoryOptions = [
    ...new Set(products.map((product) => product.category).filter(Boolean)),
  ].sort();

const filteredProducts =
  products.filter(
    product => {

      const searchMatch =
        product.name
          .toLowerCase()
          .includes(
            search.toLowerCase()
          );

      const categoryMatch =
        category === "All" ||
        product.category ===
          category;
const budgetMatch =
  budget === "All" ||
  product.budget === budget;

      return (
        searchMatch &&
        categoryMatch  && budgetMatch
      );
    }
  );
 const finalProducts = [...filteredProducts];


if (sort === "high") {

  finalProducts.sort(
    (a, b) =>
      b.rating - a.rating
  ); }  else if (sort === "low") {
    finalProducts.sort((a, b) => a.rating - b.rating);
  }


 return (
   <>
     <h1>Popular Products</h1>
     <Link to="/add-product" className='view-btn'>
 Add Product
</Link>
<div className="filters">

  <input
    type="text"
    placeholder="Search Product"
    value={search}
    onChange={(e)=>
      setSearch(e.target.value)
    }
  />

  <select
    value={category}
    onChange={(e)=>
      setCategory(e.target.value)
    }
  >
    <option>All</option>
    <option>Electronics</option>
    <option>Fashion</option>
    <option>Footwear</option>
    <option>Accessories</option>
  </select>

  <select
    value={budget}
    onChange={(e)=>
      setBudget(e.target.value)
    }
  >
    <option>All</option>
    <option>Low</option>
    <option>Medium</option>
    <option>High</option>
  </select>

  <select
    value={sort}
    onChange={(e)=>
      setSort(e.target.value)
    }
  >
    <option value="">
      Sort Rating
    </option>

    <option value="high">
      High To Low
    </option>

    <option value="low">
      Low To High
    </option>
  </select>

</div>

     <div className="products">
       {finalProducts.map((product) => (
         <ProductCard
           key={product.id}
           product={product}
           onDelete={deleteProduct}
         />
       ))}
     </div>
   </>
 );

}
export default Products;
